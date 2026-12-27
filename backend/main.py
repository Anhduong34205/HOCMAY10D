"""VivaCode: persistent learning, contextual tutoring and isolated grading.

Run from backend/: python -m uvicorn main:app --host 127.0.0.1 --port 8000
"""
import asyncio
import csv
import hashlib
import io
import json
import os
import re
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).resolve().parent / ".env")

import content
import intelligence
import judges
import viva
from execution import GRADER_VERSION, JobManager
from store import Store, encode, now, uid

COOKIE = "vivacode_session"


class DraftRequest(BaseModel):
    code: str = Field(max_length=65536)
    filename: str = Field(default="main.py", max_length=80)
    stdin_input: str = Field(default="", max_length=65536)
    revision: Optional[int] = Field(default=None, ge=0)


class RunRequest(BaseModel):
    code: str = Field(max_length=65536)
    stdin_input: str = Field(default="", max_length=65536)
    exercise_id: Optional[str] = None
    language: Literal["python"] = "python"


class SubmissionRequest(BaseModel):
    code: str = Field(max_length=65536)
    idempotency_key: str = Field(default_factory=uid, min_length=8, max_length=128)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    code: str = Field(default="", max_length=65536)
    exercise_id: Optional[str] = None
    conversation_id: Optional[str] = None
    mode: Literal["explain", "hint", "debug"] = "explain"
    hint_level: int = Field(default=1, ge=1, le=3)


class VivaAnswerRequest(BaseModel):
    answers: list[str] = Field(min_length=1, max_length=10)


class ConversationRequest(BaseModel):
    exercise_id: Optional[str] = None
    title: str = Field(default="Cuộc trò chuyện mới", min_length=1, max_length=120)


class CodeRequest(BaseModel):
    code: str = Field(max_length=65536)


class QuizAttemptRequest(BaseModel):
    answers: list[int] = Field(max_length=50)


def create_app(db_path=None, runner=None, tutor=None):
    store = Store(db_path)
    jobs = JobManager(store, runner)
    assistant = tutor or intelligence.Tutor()

    @asynccontextmanager
    async def lifespan(app):
        store.recover()
        yield
        await jobs.shutdown()

    app = FastAPI(title="VivaCode Learning API", version="2.0.0", lifespan=lifespan)
    app.state.store, app.state.jobs, app.state.tutor = store, jobs, assistant
    app.state.chat_locks = {}
    origins = os.getenv("VIVACODE_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173,http://localhost:8080,http://127.0.0.1:8080").split(",")
    app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True,
                       allow_methods=["GET", "POST", "PUT", "OPTIONS"], allow_headers=["Content-Type"])

    @app.middleware("http")
    async def learner_session(request: Request, call_next):
        if not request.url.path.startswith("/api/"):
            return await call_next(request)
        origin = request.headers.get("origin")
        if request.method in {"POST", "PUT", "DELETE"} and origin and origin not in origins:
            return Response(content=encode({"detail": "Origin không được phép."}), status_code=403, media_type="application/json")
        learner, new_token = store.session(request.cookies.get(COOKIE))
        request.state.owner = learner
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-store"
        if new_token:
            response.set_cookie(COOKIE, new_token, httponly=True, samesite="lax", max_age=365 * 86400,
                                secure=os.getenv("VIVACODE_COOKIE_SECURE", "0") == "1", path="/")
        return response

    def owner(request):
        return request.state.owner

    def require_exercise(exercise_id):
        exercise = content.exercise_by_id(exercise_id)
        if not exercise:
            raise HTTPException(404, "Không tìm thấy bài tập.")
        return exercise

    def require_lesson(lesson_id):
        lesson = content.lesson_by_id(lesson_id)
        if not lesson:
            raise HTTPException(404, "Không tìm thấy bài học.")
        return lesson

    def job_row(job_id, learner):
        row = store.one("SELECT * FROM jobs WHERE id=? AND owner=?", (job_id, learner))
        if not row:
            raise HTTPException(404, "Không tìm thấy job.")
        return row

    def job_public(row):
        submission = store.one("SELECT id FROM submissions WHERE job_id=?", (row["id"],))
        return {"id": row["id"], "job_id": row["id"], "type": row["type"], "status": row["status"],
                "exercise_id": row["exercise_id"], "code": row["code"], "stdin_input": row["stdin_input"],
                "exercise_version": row["exercise_version"], "grader_version": row["grader_version"],
                "created_at": row["created_at"], "started_at": row["started_at"], "finished_at": row["finished_at"],
                "score": None, "stdout": "", "stderr": "", "test_results": [],
                "error": json.loads(row["result"]).get("message") if row["status"] == "system_error" else None,
                **json.loads(row["result"]), "submission_id": submission["id"] if submission else None}

    def exercise_progress(learner):
        rows = store.all("SELECT exercise_id,exercise_version,status,result FROM jobs WHERE owner=? AND type='submission'", (learner,))
        stats = {}
        versions = {item["id"]: content.exercise_version(item) for item in content.exercises()}
        for row in rows:
            if row["exercise_version"] != versions.get(row["exercise_id"]):
                continue
            result = json.loads(row["result"])
            entry = stats.setdefault(row["exercise_id"], {"status": "in_progress", "best_score": None, "attempts": 0})
            entry["attempts"] += 1
            score = result.get("score")
            if score is not None:
                entry["best_score"] = max(entry["best_score"] or 0, score)
            if result.get("verdict") == "Accepted":
                entry["status"] = "completed"
        for row in store.all("SELECT exercise_id FROM drafts WHERE owner=?", (learner,)):
            stats.setdefault(row["exercise_id"], {"status": "in_progress", "best_score": None, "attempts": 0})
        return stats

    def summaries(learner):
        stats = exercise_progress(learner)
        return [{key: value for key, value in {**content.public_exercise(exercise),
                **stats.get(exercise["id"], {"status": "not_started", "best_score": None, "attempts": 0})}.items()
                if key not in {"test_cases", "starter_code", "constraints", "input_format", "output_format"}}
                for exercise in content.exercises()]

    def conversation_row(conversation_id, learner):
        row = store.one("SELECT * FROM conversations WHERE id=? AND owner=?", (conversation_id, learner))
        if not row:
            raise HTTPException(404, "Không tìm thấy cuộc hội thoại.")
        return row

    def create_conversation(learner, exercise_id, title):
        if exercise_id:
            require_exercise(exercise_id)
        conversation_id = uid()
        store.execute("INSERT INTO conversations VALUES(?,?,?,?,?,?)", (conversation_id, learner, exercise_id, title[:120], now(), now()))
        return conversation_row(conversation_id, learner)

    def message_list(conversation_id):
        rows = store.all("SELECT * FROM messages WHERE conversation_id=? ORDER BY rowid", (conversation_id,))
        return [{**row, "sources": json.loads(row["sources"])} for row in rows]

    @app.get("/")
    def root():
        return {"name": "VivaCode Learning API", "version": "2.0.0", "docs": "/docs"}

    @app.post("/api/sessions")
    def session(request: Request):
        return {"id": owner(request), "kind": "anonymous", "persistent": True}

    @app.get("/api/health")
    @app.get("/api/status")
    async def health():
        runner_state = await asyncio.to_thread(jobs.runner.health)
        pool_summary = intelligence.KEY_POOL.summary()
        return {"status": "ok", "version": "2.0.0", "runner": runner_state,
                "ai": {"configured": intelligence.configured(), "model": intelligence.model_name(),
                       "offline": os.getenv("VIVACODE_AI_OFFLINE", "0") == "1", "fallback": "local",
                       "last_provider": getattr(assistant, "last_provider", None),
                       "last_model": getattr(assistant, "last_model", None),
                       "last_key": getattr(assistant, "last_key", None),
                       "last_intent": getattr(assistant, "last_intent", None),
                       "last_error": getattr(assistant, "last_error", None),
                       "key_pool": pool_summary},
                "api_configured": intelligence.configured(), "data_loaded": {
                    "exercises": len(content.exercises()), "lessons": len(content.read("lessons"))}}

    @app.get("/api/ai/keys")
    def ai_keys_status():
        return intelligence.KEY_POOL.summary()

    @app.get("/api/exercises")
    def list_exercises(request: Request, topic: str = "", difficulty: str = "", q: str = "", status: str = ""):
        items = summaries(owner(request))
        if topic:
            items = [item for item in items if topic.casefold() in item.get("topic", "").casefold()]
        if difficulty:
            aliases = {"easy": "Dễ", "medium": "Trung bình", "hard": "Khó"}
            match = aliases.get(difficulty.lower(), difficulty).casefold()
            items = [item for item in items if item.get("difficulty", "").casefold() == match]
        if q:
            query = q.casefold()
            items = [item for item in items if query in (item["title"] + " " + item.get("description", "") + " " + " ".join(item.get("tags", []))).casefold()]
        if status:
            items = [item for item in items if item["status"] == status]
        return items

    @app.get("/api/exercises/{exercise_id}")
    def get_exercise(exercise_id: str, request: Request):
        exercise = require_exercise(exercise_id)
        return {**content.public_exercise(exercise), **exercise_progress(owner(request)).get(
            exercise_id, {"status": "not_started", "best_score": None, "attempts": 0})}

    def record_hint(learner, exercise_id, level):
        store.execute("INSERT OR IGNORE INTO hint_usage VALUES(?,?,?,?)", (learner, exercise_id, int(level), now()))

    @app.post("/api/exercises/{exercise_id}/hints/{level}")
    def use_hint(exercise_id: str, level: int, request: Request):
        """Ghi nhận sinh viên đã mở gợi ý cấp `level` (ảnh hưởng hệ số tự lực C_hint)."""
        require_exercise(exercise_id)
        if level not in (1, 2, 3):
            raise HTTPException(422, "Cấp gợi ý phải là 1, 2 hoặc 3.")
        record_hint(owner(request), exercise_id, level)
        row = store.one("SELECT MAX(level) AS level FROM hint_usage WHERE owner=? AND exercise_id=?", (owner(request), exercise_id))
        return {"exercise_id": exercise_id, "max_hint_level": row["level"], "c_hint": judges.c_hint(row["level"])}

    # ---------- Code Viva (pha P4) + Giám khảo J3 ----------
    def viva_public(row):
        questions = json.loads(row["questions"])
        result = json.loads(row["result"]) if row["result"] else None
        return {"id": row["id"], "submission_id": row["submission_id"], "exercise_id": row["exercise_id"],
                "status": row["status"], "provider": row["provider"],
                "questions": [{"index": i + 1, "question": q["question"], "focus": q.get("focus", "")} for i, q in enumerate(questions)],
                "answers": json.loads(row["answers"]) if row["answers"] else None, "result": result,
                "created_at": row["created_at"], "updated_at": row["updated_at"]}

    def accepted_submission(submission_id, learner):
        sub = store.one("SELECT * FROM submissions WHERE id=? AND owner=?", (submission_id, learner))
        if not sub:
            raise HTTPException(404, "Không tìm thấy bài nộp.")
        job = store.one("SELECT * FROM jobs WHERE id=?", (sub["job_id"],))
        result = json.loads(job["result"]) if job else {}
        if not job or job["status"] != "completed" or result.get("verdict") != "Accepted":
            raise HTTPException(409, "Chỉ vấn đáp Code Viva sau khi bài nộp đạt 100% test.")
        return sub, job, result

    @app.post("/api/submissions/{submission_id}/viva", status_code=201)
    async def start_viva(submission_id: str, request: Request):
        learner = owner(request)
        existing = store.one("SELECT * FROM vivas WHERE submission_id=? AND owner=?", (submission_id, learner))
        if existing:
            return viva_public(existing)
        sub, job, _ = accepted_submission(submission_id, learner)
        exercise = require_exercise(sub["exercise_id"])
        questions, provider = await viva.generate_questions(job["code"], exercise)
        viva_id = uid()
        store.execute("INSERT OR IGNORE INTO vivas(id,owner,submission_id,job_id,exercise_id,questions,status,provider,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
                      (viva_id, learner, submission_id, job["id"], sub["exercise_id"], encode(questions), "pending", provider, now(), now()))
        return viva_public(store.one("SELECT * FROM vivas WHERE submission_id=? AND owner=?", (submission_id, learner)))

    @app.get("/api/submissions/{submission_id}/viva")
    def get_viva(submission_id: str, request: Request):
        row = store.one("SELECT * FROM vivas WHERE submission_id=? AND owner=?", (submission_id, owner(request)))
        if not row:
            raise HTTPException(404, "Bài nộp này chưa có phiên vấn đáp.")
        return viva_public(row)

    @app.post("/api/vivas/{viva_id}/answers")
    async def answer_viva(viva_id: str, payload: VivaAnswerRequest, request: Request):
        learner = owner(request)
        row = store.one("SELECT * FROM vivas WHERE id=? AND owner=?", (viva_id, learner))
        if not row:
            raise HTTPException(404, "Không tìm thấy phiên vấn đáp.")
        if row["status"] == "graded":
            return viva_public(row)
        questions = json.loads(row["questions"])
        answers = [a.strip()[:3000] for a in payload.answers]
        if len(answers) != len(questions) or not all(answers):
            raise HTTPException(422, "Hãy trả lời đầy đủ tất cả câu hỏi vấn đáp.")
        job = store.one("SELECT * FROM jobs WHERE id=?", (row["job_id"],))
        exercise = require_exercise(row["exercise_id"])
        graded, provider = await viva.grade_answers(questions, answers, job["code"], exercise)
        l3 = viva.j3_level(graded)
        job_result = json.loads(job["result"])
        mj = job_result.get("multi_judge") or {}
        levels = mj.get("levels") or {}
        l1 = levels.get("j1_execution", judges.j1_level(job_result.get("score")))
        l2 = levels.get("j2_structure")
        if l2 is None:
            l2, _ = judges.j2_level(job["code"], exercise)
        summary = {**mj, **judges.aggregate(l1, l2, l3, mj.get("max_hint_level", 0)), "viva_required": False}
        result = {"per_question": graded, "j3_level": l3, "grader": provider, "multi_judge": summary}
        with store.connect() as db:
            db.execute("UPDATE vivas SET answers=?, result=?, status='graded', updated_at=? WHERE id=?",
                       (encode(answers), encode(result), now(), viva_id))
            db.execute("UPDATE jobs SET result=? WHERE id=?", (encode({**job_result, "multi_judge": summary}), job["id"]))
        return viva_public(store.one("SELECT * FROM vivas WHERE id=?", (viva_id,)))

    @app.get("/api/exercises/{exercise_id}/hint-guide")
    def get_exercise_hint_guide(exercise_id: str):
        exercise = require_exercise(exercise_id)
        hints = exercise.get("hints", [])
        ref_code = (exercise.get("reference_solution") or exercise.get("starter_code") or "").strip()
        tests = [t for t in content.all_tests(exercise) if not t.get("is_hidden")]
        h1 = hints[0] if len(hints) >= 1 else "Xác định rõ dữ liệu đầu vào (Input) và kết quả cần in ra (Output)."
        h2 = hints[1] if len(hints) >= 2 else h1
        h3 = hints[2] if len(hints) >= 3 else "Kiểm tra kỹ các trường hợp biên (như N = 1, số âm hoặc chuỗi rỗng)."
        tags = exercise.get("tags", [])
        header_comment = (
            f"# [Viva AI - Gợi ý Cấp 3] Code mẫu bài: {exercise['title']}\n"
            f"# Bước 1: {h1}\n"
            f"# Bước 2: {h2}\n"
        )
        annotated_code = f"{header_comment}{ref_code}\n" if ref_code else ""
        return {
            "exercise_id": exercise["id"],
            "title": exercise["title"],
            "topic": exercise.get("topic", ""),
            "difficulty": exercise.get("difficulty", ""),
            "tags": tags,
            "level_1": {
                "title": "Cấp 1 — Định hướng tư duy & Hiểu bài toán",
                "summary": h1,
                "details": [
                    f"Phân tích Đầu vào (Input): {exercise.get('input_format') or 'Đọc dữ liệu từ stdin bằng hàm input().'}",
                    f"Phân tích Đầu ra (Output): {exercise.get('output_format') or 'In kết quả chuẩn xác ra stdout bằng hàm print().'}",
                    f"Chủ đề & Từ khóa gợi mở: {exercise.get('topic', 'Python')} ({', '.join(tags) if tags else 'input, print'})",
                ],
            },
            "level_2": {
                "title": "Cấp 2 — Thuật toán chi tiết & Lưu ý trường hợp biên",
                "summary": h2,
                "edge_case_tip": h3,
                "steps": [
                    f"Bước 1 (Đọc & Ép kiểu dữ liệu): Đọc từ stdin và chuyển sang kiểu dữ liệu phù hợp ({', '.join(tags[:2]) if tags else 'int/str'}).",
                    f"Bước 2 (Triển khai thuật toán): {h2}",
                    f"Bước 3 (Kiểm tra biên & Xuất kết quả): {h3}",
                ],
            },
            "level_3": {
                "title": "Cấp 3 — AI Tự động viết Code mẫu & Chạy thử",
                "summary": "Mã nguồn mẫu chuẩn xác kèm chú thích từng bước, sẵn sàng nạp vào Editor và chạy thử ngay trên Terminal.",
                "sample_code": annotated_code,
                "raw_code": ref_code + "\n" if ref_code else "",
                "sample_stdin": tests[0]["input"].rstrip("\n") if tests else "",
                "expected_output": tests[0]["expected_output"].rstrip("\n") if tests else "",
            },
        }

    @app.get("/api/exercises/{exercise_id}/draft")
    def get_draft(exercise_id: str, request: Request):
        exercise = require_exercise(exercise_id)
        row = store.one("SELECT code,filename,stdin_input,revision,updated_at FROM drafts WHERE owner=? AND exercise_id=?", (owner(request), exercise_id))
        # Bài thường mở trình soạn thảo trống; chỉ bài "Thử thách sửa lỗi" mới nạp sẵn code lỗi.
        starter = exercise.get("starter_code", "") if exercise.get("topic") == "Thử thách sửa lỗi" else ""
        if row and starter == "" and (row["code"] or "").strip() == (exercise.get("starter_code") or "").strip():
            row = {**row, "code": ""}
        return row or {"code": starter, "filename": "main.py", "stdin_input": "", "revision": 0, "updated_at": None}

    @app.put("/api/exercises/{exercise_id}/draft")
    def save_draft(exercise_id: str, payload: DraftRequest, request: Request):
        require_exercise(exercise_id)
        if not re.fullmatch(r"[\w .-]+\.py", payload.filename, flags=re.UNICODE) or payload.filename.startswith("."):
            raise HTTPException(422, "Tên file phải kết thúc bằng .py và không chứa đường dẫn.")
        learner = owner(request)
        with store.connect() as db:
            previous = db.execute("SELECT revision FROM drafts WHERE owner=? AND exercise_id=?", (learner, exercise_id)).fetchone()
            revision = previous["revision"] if previous else 0
            if payload.revision is not None and payload.revision != revision:
                raise HTTPException(409, {"message": "Bản nháp đã thay đổi trong tab khác. Hãy tải lại bản mới.", "revision": revision})
            db.execute("INSERT INTO drafts VALUES(?,?,?,?,?,?,?) ON CONFLICT(owner,exercise_id) DO UPDATE SET "
                       "code=excluded.code,filename=excluded.filename,stdin_input=excluded.stdin_input,revision=excluded.revision,updated_at=excluded.updated_at",
                       (learner, exercise_id, payload.code, payload.filename, payload.stdin_input, revision + 1, now()))
        return get_draft(exercise_id, request)

    @app.post("/api/runs", status_code=202)
    @app.post("/api/run", status_code=202)
    async def run_code(payload: RunRequest, request: Request):
        exercise = require_exercise(payload.exercise_id) if payload.exercise_id else None
        learner = owner(request)
        active = store.one("SELECT COUNT(*) AS count FROM jobs WHERE owner=? AND status IN ('queued','running','cancelling')", (learner,))["count"]
        if active >= 4:
            raise HTTPException(429, "Hãy chờ hoặc dừng job cũ trước khi chạy thêm.")
        job_id = uid()
        store.execute("INSERT INTO jobs(id,owner,type,exercise_id,code,stdin_input,status,exercise_version,grader_version,created_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
                      (job_id, learner, "run", payload.exercise_id, payload.code, payload.stdin_input, "queued",
                       content.exercise_version(exercise) if exercise else None, GRADER_VERSION, now()))
        jobs.start(job_id)
        return job_public(job_row(job_id, learner))

    @app.get("/api/jobs/{job_id}")
    def get_job(job_id: str, request: Request):
        return job_public(job_row(job_id, owner(request)))

    @app.post("/api/jobs/{job_id}/cancel")
    async def cancel_job(job_id: str, request: Request):
        job_row(job_id, owner(request))
        await jobs.cancel(job_id)
        return job_public(job_row(job_id, owner(request)))

    @app.post("/api/exercises/{exercise_id}/submissions", status_code=202)
    async def submit(exercise_id: str, payload: SubmissionRequest, request: Request):
        exercise = require_exercise(exercise_id)
        learner = owner(request)
        digest = hashlib.sha256((payload.code + "\0" + content.exercise_version(exercise)).encode()).hexdigest()
        created = False
        with store.connect() as db:
            existing = db.execute("SELECT * FROM submissions WHERE owner=? AND exercise_id=? AND idempotency_key=?",
                                  (learner, exercise_id, payload.idempotency_key)).fetchone()
            if existing:
                if existing["request_hash"] != digest:
                    raise HTTPException(409, "Idempotency key đã dùng cho một bản code khác.")
                job_id = existing["job_id"]
            else:
                active = db.execute("SELECT COUNT(*) FROM jobs WHERE owner=? AND status IN ('queued','running','cancelling')", (learner,)).fetchone()[0]
                if active >= 4:
                    raise HTTPException(429, "Bạn có nhiều job đang chạy. Hãy chờ hoặc dừng job cũ.")
                job_id, submission_id = uid(), uid()
                tests = content.all_tests(exercise)
                for case in tests:
                    case["time_limit"] = exercise.get("time_limit", 3)
                db.execute("INSERT INTO jobs(id,owner,type,exercise_id,code,stdin_input,status,test_snapshot,exercise_version,grader_version,created_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                           (job_id, learner, "submission", exercise_id, payload.code, "", "queued", encode(tests),
                            content.exercise_version(exercise), GRADER_VERSION, now()))
                db.execute("INSERT INTO submissions VALUES(?,?,?,?,?,?,?)", (submission_id, learner, exercise_id,
                           job_id, payload.idempotency_key, digest, now()))
                created = True
        if created:
            jobs.start(job_id)
        return job_public(job_row(job_id, learner))

    @app.get("/api/exercises/{exercise_id}/submissions")
    def submission_list(exercise_id: str, request: Request):
        require_exercise(exercise_id)
        rows = store.all("SELECT j.* FROM submissions s JOIN jobs j ON j.id=s.job_id WHERE s.owner=? AND s.exercise_id=? ORDER BY s.created_at DESC", (owner(request), exercise_id))
        return [job_public(row) for row in rows]

    @app.get("/api/submissions/{submission_id}")
    def submission_detail(submission_id: str, request: Request):
        row = store.one("SELECT j.* FROM submissions s JOIN jobs j ON j.id=s.job_id WHERE s.owner=? AND s.id=?", (owner(request), submission_id))
        if not row:
            raise HTTPException(404, "Không tìm thấy bài nộp.")
        return job_public(row)

    @app.post("/api/conversations", status_code=201)
    def new_conversation(payload: ConversationRequest, request: Request):
        return create_conversation(owner(request), payload.exercise_id, payload.title)

    @app.get("/api/conversations")
    def conversations(request: Request, exercise_id: Optional[str] = None):
        if exercise_id:
            return store.all("SELECT id,exercise_id,title,created_at,updated_at FROM conversations WHERE owner=? AND exercise_id=? ORDER BY updated_at DESC", (owner(request), exercise_id))
        return store.all("SELECT id,exercise_id,title,created_at,updated_at FROM conversations WHERE owner=? ORDER BY updated_at DESC", (owner(request),))

    @app.get("/api/conversations/{conversation_id}/messages")
    def conversation_messages(conversation_id: str, request: Request):
        conversation_row(conversation_id, owner(request))
        return message_list(conversation_id)

    async def perform_chat(payload, request):
        learner = owner(request)
        if not payload.message.strip():
            raise HTTPException(422, "Hãy nhập câu hỏi.")
        exercise = require_exercise(payload.exercise_id) if payload.exercise_id else None
        if payload.conversation_id:
            conversation = conversation_row(payload.conversation_id, learner)
            if conversation["exercise_id"] != payload.exercise_id:
                raise HTTPException(409, "Cuộc trò chuyện thuộc một ngữ cảnh bài tập khác.")
        else:
            conversation = create_conversation(learner, payload.exercise_id, payload.message[:80])
        conversation_id = conversation["id"]
        lock = app.state.chat_locks.setdefault(conversation_id, asyncio.Lock())
        async with lock:
            history = message_list(conversation_id)
            latest = store.one("SELECT result FROM jobs WHERE owner=? AND exercise_id=? AND type='submission' AND status='completed' ORDER BY created_at DESC LIMIT 1",
                               (learner, payload.exercise_id)) if exercise else None
            feedback = json.loads(latest["result"]) if latest else None
            if payload.mode == "hint" and exercise:
                record_hint(learner, exercise["id"], payload.hint_level)
            result = await assistant.generate(payload.message, payload.code, exercise, payload.mode, payload.hint_level, history, feedback)
            with store.connect() as db:
                for role, text, provider, sources in (("user", payload.message, "user", []),
                                                     ("assistant", result["response"], result["provider"], result.get("sources", []))):
                    db.execute("INSERT INTO messages VALUES(?,?,?,?,?,?,?,?)", (uid(), conversation_id, role, text,
                               payload.mode, provider, encode(sources), now()))
                db.execute("UPDATE conversations SET updated_at=? WHERE id=?", (now(), conversation_id))
            return {**result, "conversation_id": conversation_id}

    @app.post("/api/chat")
    async def chat(payload: ChatRequest, request: Request):
        return await perform_chat(payload, request)

    @app.post("/api/conversations/{conversation_id}/messages")
    async def conversation_chat(conversation_id: str, payload: ChatRequest, request: Request):
        conversation = conversation_row(conversation_id, owner(request))
        payload.conversation_id, payload.exercise_id = conversation_id, conversation["exercise_id"]
        return await perform_chat(payload, request)

    @app.post("/api/code/analyze")
    async def analyze_code(payload: CodeRequest):
        return await asyncio.to_thread(intelligence.analyze, payload.code)

    @app.post("/api/code/format")
    async def format_code(payload: CodeRequest):
        return await asyncio.to_thread(intelligence.format_code, payload.code)

    @app.get("/api/knowledge/search")
    def knowledge_search(q: str = ""):
        if not q.strip():
            raise HTTPException(422, "Thiếu câu hỏi tìm kiếm.")
        return {"results": intelligence.retrieve(q), "method": "bm25", "external_search": False}

    @app.get("/api/lessons")
    def lessons(request: Request):
        completed = {row["lesson_id"] for row in store.all("SELECT lesson_id FROM lesson_completions WHERE owner=?", (owner(request),))}
        return [{**lesson, "completed": lesson["id"] in completed} for lesson in content.read("lessons")]

    @app.get("/api/lessons/{lesson_id}")
    def lesson(lesson_id: str, request: Request):
        item = require_lesson(lesson_id)
        completed = bool(store.one("SELECT 1 FROM lesson_completions WHERE owner=? AND lesson_id=?", (owner(request), lesson_id)))
        return {**item, "completed": completed}

    @app.post("/api/lessons/{lesson_id}/complete")
    def complete_lesson(lesson_id: str, request: Request):
        require_lesson(lesson_id)
        store.execute("INSERT OR IGNORE INTO lesson_completions VALUES(?,?,?)", (owner(request), lesson_id, now()))
        return {"lesson_id": lesson_id, "completed": True}

    @app.get("/api/quizzes")
    def quizzes():
        return [content.public_quiz(quiz) for quiz in content.read("quizzes")]

    @app.get("/api/lessons/{lesson_id}/quiz")
    def lesson_quiz(lesson_id: str):
        require_lesson(lesson_id)
        quiz = content.quiz_by_id(lesson_id)
        if not quiz:
            raise HTTPException(404, "Bài học chưa có quiz.")
        return content.public_quiz(quiz)

    @app.get("/api/quizzes/{quiz_id}")
    def quiz_detail(quiz_id: str):
        quiz = content.quiz_by_id(quiz_id)
        if not quiz:
            raise HTTPException(404, "Không tìm thấy quiz.")
        return content.public_quiz(quiz)

    @app.post("/api/quizzes/{quiz_id}/attempts")
    def attempt_quiz(quiz_id: str, payload: QuizAttemptRequest, request: Request):
        quiz = content.quiz_by_id(quiz_id)
        if not quiz:
            raise HTTPException(404, "Không tìm thấy quiz.")
        questions = quiz["questions"]
        if len(payload.answers) != len(questions) or any(not 0 <= answer < len(question["options"]) for answer, question in zip(payload.answers, questions)):
            raise HTTPException(422, "Hãy trả lời đầy đủ các câu hỏi bằng lựa chọn hợp lệ.")
        results = [{"question_id": q["id"], "correct": answer == q["correct_index"],
                    "correct_answer": q["correct_index"], "explanation": q.get("explanation", "")}
                   for answer, q in zip(payload.answers, questions)]
        correct = sum(item["correct"] for item in results)
        result = {"id": uid(), "quiz_id": quiz["id"], "lesson_id": quiz.get("lesson_id"),
                  "score": (100 * correct) // len(results), "correct": correct, "total": len(results), "results": results}
        store.execute("INSERT INTO quiz_attempts VALUES(?,?,?,?,?,?,?)", (result["id"], owner(request), quiz["id"], quiz.get("lesson_id", ""), encode(payload.answers), encode(result), now()))
        return result

    @app.get("/api/quizzes/{quiz_id}/attempts")
    def quiz_attempts(quiz_id: str, request: Request):
        quiz = content.quiz_by_id(quiz_id)
        if not quiz:
            raise HTTPException(404, "Không tìm thấy quiz.")
        return [{**json.loads(row["result"]), "created_at": row["created_at"]} for row in store.all(
            "SELECT result,created_at FROM quiz_attempts WHERE owner=? AND quiz_id=? ORDER BY created_at DESC", (owner(request), quiz["id"]))]

    @app.get("/api/progress")
    def progress(request: Request):
        items = summaries(owner(request))
        complete = [item for item in items if item["status"] == "completed"]
        attempted = [item for item in items if item["status"] != "not_started"]
        completed_lessons = store.all("SELECT lesson_id,completed_at FROM lesson_completions WHERE owner=?", (owner(request),))
        attempts = store.all("SELECT result,created_at,lesson_id FROM quiz_attempts WHERE owner=? ORDER BY created_at DESC", (owner(request),))
        recent = store.all("SELECT j.* FROM submissions s JOIN jobs j ON s.job_id=j.id WHERE s.owner=? ORDER BY s.created_at DESC LIMIT 10", (owner(request),))
        topics = list(dict.fromkeys(item["topic"] for item in items))
        skills = [{"name": topic, "progress": (100 * sum(item["topic"] == topic for item in complete)) //
                   max(1, sum(item["topic"] == topic for item in items))} for topic in topics]
        finished = [{"id": item["id"], "title": item["title"], "difficulty": item["difficulty"],
                     "best_score": item["best_score"], "completed_date": next(
                         (row["finished_at"] for row in recent if row["exercise_id"] == item["id"] and
                          json.loads(row["result"]).get("verdict") == "Accepted"), None)} for item in complete]
        profile = {"name": "Người học VivaCode", "session_id": owner(request),
                   "department": "Lộ trình Python", "level": 1 + len(complete) // 4,
                   "xp": sum(item["best_score"] or 0 for item in items),
                   "stats": {"exercises_completed": len(complete), "study_hours": 0,
                             "documents_read": len(completed_lessons), "streak_days": 0},
                   "skills": skills, "completed_exercises": finished,
                   "weaknesses": [{"topic": item["name"], "detail": "Tiếp tục luyện tập để hoàn thành các bài trong chủ đề."}
                                  for item in skills if item["progress"] < 100]}
        return {"profile": profile,
                "overall_progress": (100 * len(complete)) // max(1, len(items)),
                "recent_activity": [{"type": "submission", "action": "Nộp bài", "title": row["exercise_id"],
                                     "date": row["created_at"], "created_at": row["created_at"],
                                     "detail": json.loads(row["result"]).get("verdict", row["status"]),
                                     "score": json.loads(row["result"]).get("score")} for row in recent],
                "total_exercises": len(items), "completed_exercises": len(complete), "completed_count": len(complete),
                "attempted_exercises": len(attempted), "completion_rate": (100 * len(complete)) // max(1, len(items)),
                "total_lessons": len(content.read("lessons")), "completed_lessons": len(completed_lessons),
                "lesson_completions": completed_lessons, "exercise_progress": items,
                "total_submissions": store.one("SELECT COUNT(*) AS count FROM submissions WHERE owner=?", (owner(request),))["count"],
                "average_score": round(sum(item["best_score"] for item in items if item["best_score"] is not None) / max(1, sum(item["best_score"] is not None for item in items)), 1),
                "recent_submissions": [job_public(row) for row in recent],
                "quiz_attempts": [{**json.loads(row["result"]), "created_at": row["created_at"]} for row in attempts],
                "topic_progress": [{"topic": topic, "total": sum(item["topic"] == topic for item in items),
                                    "completed": sum(item["topic"] == topic for item in complete)} for topic in topics]}

    @app.get("/api/progress/export")
    def export_progress(request: Request):
        rows = store.all("SELECT j.*,s.id AS submission_id FROM submissions s JOIN jobs j ON s.job_id=j.id WHERE s.owner=? ORDER BY s.created_at DESC", (owner(request),))
        out = io.StringIO()
        writer = csv.writer(out)
        writer.writerow(["submission_id", "exercise_id", "exercise_version", "created_at", "status", "score", "verdict"])
        for row in rows:
            result = json.loads(row["result"])
            writer.writerow([row["submission_id"], row["exercise_id"], row["exercise_version"], row["created_at"], row["status"], result.get("score"), result.get("verdict", "")])
        return Response(content="\ufeff" + out.getvalue(), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": 'attachment; filename="vivacode-progress.csv"'})

    @app.get("/api/learning-path")
    def learning_path(request: Request):
        lesson_stats = {row["lesson_id"] for row in store.all("SELECT lesson_id FROM lesson_completions WHERE owner=?", (owner(request),))}
        exercise_stats = exercise_progress(owner(request))
        chapters = content.read("learning_paths")
        for chapter in chapters:
            goals = chapter.get("sub_goals", [])
            for goal in goals:
                if goal.get("lesson_id"):
                    goal["status"] = "completed" if goal["lesson_id"] in lesson_stats else "available"
                elif goal.get("exercise_id"):
                    goal["status"] = exercise_stats.get(goal["exercise_id"], {}).get("status", "available")
                else:
                    goal["status"] = "available"
            chapter["progress"] = (100 * sum(goal["status"] == "completed" for goal in goals)) // max(1, len(goals))
        return {"path": chapters}

    @app.get("/api/learning-path/recommend")
    @app.get("/api/recommendation")
    def recommend(request: Request):
        items = summaries(owner(request))
        recommended = next((item for item in items if item["status"] == "in_progress"), None) or next((item for item in items if item["status"] != "completed"), None)
        recommendation = {"chapter": recommended.get("topic", ""), "topic": recommended["title"],
                          "difficulty": recommended["difficulty"], "description": recommended.get("description", ""),
                          "exercise_id": recommended["id"]} if recommended else None
        return {"recommendation": recommendation, "exercise": recommended, "exercise_id": recommended["id"] if recommended else None,
                "message": f"Tiếp tục bài {recommended['title']}." if recommended else "Bạn đã hoàn thành toàn bộ bài tập hiện tại!"}

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
