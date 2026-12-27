"""Sourced local retrieval, Python AST diagnostics, and Multi-Key Gemini Agent adapter.

Connects to the 5-key pool in D:\\baocaonghiencuukhoahoc\\api.txt (and .env) with
Round-Robin load balancing, automatic key failover, model fallback
(gemini-3-flash-preview -> gemini-2.5-flash), contextual intent classification,
and Socratic anti-leak guardrails.
"""

import ast
import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import threading
import time
import unicodedata
from collections import Counter
from pathlib import Path

import content

STOP = set("va la cua co mot nhung cac cho trong voi toi ban minh hay gi thi duoc khong de nay nhu the nao python".split())
BUILTIN_SHADOW_TARGETS = {"sum", "max", "min", "list", "dict", "set", "str", "int", "float", "len", "range", "input", "print"}

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_KEYS_FILE = ROOT_DIR / "api.txt"


def tokens(text):
    plain = unicodedata.normalize("NFKD", text.lower().replace("đ", "d"))
    plain = "".join(ch for ch in plain if not unicodedata.combining(ch))
    return [word for word in re.findall(r"[a-z0-9_]+", plain) if len(word) > 1 and word not in STOP]


def retrieve(query, limit=3):
    docs = [dict(item, kind="knowledge") for item in content.read("knowledge_base")]
    docs += [dict(item, kind="lesson") for item in content.read("lessons")]
    corpus = [tokens(" ".join([doc.get("title", "")] * 3 + doc.get("tags", []) + [doc.get("content", "")])) for doc in docs]
    if not corpus:
        return []
    averages = sum(map(len, corpus)) / len(corpus) or 1
    query_words = set(tokens(query))
    frequencies = Counter(word for words in corpus for word in set(words))
    scored = []
    for doc, words in zip(docs, corpus):
        counts = Counter(words)
        score = 0
        for word in query_words:
            freq = counts[word]
            idf = math.log(1 + (len(docs) - frequencies[word] + .5) / (frequencies[word] + .5))
            score += idf * freq * 2.2 / (freq + 1.2 * (.25 + .75 * len(words) / averages))
        if score > 0:
            scored.append((score, doc))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [{"id": doc["id"], "title": doc["title"], "content": doc.get("content", "")[:3500],
             "kind": doc["kind"], "source_url": doc.get("source_url"),
             "source_title": doc.get("source_title"), "score": round(score, 4)} for score, doc in scored[:limit]]


def _loop_depth(node, current=0):
    max_d = current
    for child in ast.iter_child_nodes(node):
        next_d = current + 1 if isinstance(child, (ast.For, ast.AsyncFor, ast.While)) else current
        max_d = max(max_d, _loop_depth(child, next_d))
    return max_d


def analyze(code):
    diagnostics = []
    try:
        tree = ast.parse(code, filename="main.py")
    except (SyntaxError, ValueError, RecursionError) as exc:
        line = getattr(exc, "lineno", 1) or 1
        diagnostics.append({"line": line, "column": getattr(exc, "offset", 1) or 1,
                            "severity": "error", "code": type(exc).__name__,
                            "message": getattr(exc, "msg", "Mã Python chưa hợp lệ."),
                            "suggestion": "Kiểm tra dấu hai chấm, ngoặc và thụt lề tại dòng này."})
        return {"valid": False, "diagnostics": diagnostics, "line_count": len(code.splitlines()),
                "functions": [], "imports": [], "cyclomatic_complexity": 1, "loop_depth": 0, "estimated_complexity": "O(1)"}
    functions, imports = [], []
    branch_nodes = 0
    shadowed = set()

    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.IfExp, ast.comprehension)):
            branch_nodes += 1
        elif isinstance(node, ast.BoolOp):
            branch_nodes += max(0, len(node.values) - 1)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions.append(node.name)
        if isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "input" and node.args:
            diagnostics.append({"line": node.lineno, "column": node.col_offset + 1, "severity": "warning", "code": "INPUT_PROMPT",
                                "message": "input() có lời nhắc sẽ in thêm vào stdout khi chấm bài.",
                                "suggestion": "Dùng input() không có lời nhắc và tuân theo định dạng Output."})
        if isinstance(node, ast.While) and isinstance(node.test, ast.Constant) and node.test.value is True:
            if not any(isinstance(child, (ast.Break, ast.Return, ast.Raise)) for child in ast.walk(node)):
                diagnostics.append({"line": node.lineno, "column": node.col_offset + 1, "severity": "warning", "code": "POSSIBLE_INFINITE_LOOP",
                                    "message": "Vòng lặp while True chưa có lệnh thoát rõ ràng.",
                                    "suggestion": "Xem lại điều kiện dừng trước khi chạy."})
        if isinstance(node, (ast.For, ast.While)) and node.body:
            first_stmt = node.body[0]
            if isinstance(first_stmt, ast.If):
                has_return_both = (
                    any(isinstance(s, ast.Return) for s in first_stmt.body)
                    and any(isinstance(s, ast.Return) for s in first_stmt.orelse)
                )
                if has_return_both:
                    diagnostics.append({"line": first_stmt.lineno, "column": first_stmt.col_offset + 1,
                                        "severity": "warning", "code": "EARLY_RETURN_IN_LOOP",
                                        "message": "Lệnh return nằm ở cả 2 nhánh if/else ngay trong vòng lặp khiến vòng lặp dừng ở phần tử đầu tiên.",
                                        "suggestion": "Chỉ return kết quả cuối cùng sau khi vòng lặp đã duyệt hết các phần tử."})
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in BUILTIN_SHADOW_TARGETS and target.id not in shadowed:
                    shadowed.add(target.id)
                    diagnostics.append({"line": node.lineno, "column": node.col_offset + 1,
                                        "severity": "info", "code": "SHADOWING_BUILTIN",
                                        "message": f"Biến '{target.id}' trùng tên với hàm dựng sẵn của Python.",
                                        "suggestion": f"Nên đổi tên biến (ví dụ: total_{target.id} hoặc my_{target.id}) để tránh ghi đè hàm dựng sẵn."})

    loop_depth = _loop_depth(tree, 0)
    complexity_str = "O(1)" if loop_depth == 0 else ("O(N)" if loop_depth == 1 else f"O(N^{loop_depth})")
    return {
        "valid": True,
        "diagnostics": diagnostics,
        "line_count": len(code.splitlines()),
        "functions": functions,
        "imports": imports,
        "cyclomatic_complexity": 1 + branch_nodes,
        "loop_depth": loop_depth,
        "estimated_complexity": complexity_str,
    }


def classify_intent(message, code="", diagnostics=None, latest_feedback=None):
    plain = unicodedata.normalize("NFKD", (message or "").lower().replace("đ", "d"))
    plain = "".join(ch for ch in plain if not unicodedata.combining(ch))
    has_syntax_err = bool(diagnostics and not diagnostics.get("valid", True))
    has_failed_test = bool(latest_feedback and latest_feedback.get("score") is not None and latest_feedback.get("score", 100) < 100)
    is_accepted = bool(latest_feedback and latest_feedback.get("verdict") == "Accepted")

    if any(k in plain for k in ["syntaxerror", "indentationerror", "nameerror", "typeerror", "valueerror", "indexerror", "traceback", "bao loi", "loi dong"]):
        return "I2_SYNTAX_RUNTIME_DEBUG"
    if any(k in plain for k in ["test", "wrong answer", "sai", "khong dat", "ket qua", "cham bai", "output"]) and has_failed_test:
        return "I3_LOGIC_WRONG_ANSWER"
    if any(k in plain for k in ["goi y", "huong dan", "bat dau", "lam sao", "buoc tiep", "hint", "bi qua"]):
        return "I4_ALGORITHMIC_HINT"
    if any(k in plain for k in ["toi uu", "do phuc tap", "nhanh hon", "clean", "review", "nhan xet"]) or is_accepted:
        return "I5_CODE_REVIEW_OPTIMIZE"
    if any(k in plain for k in ["viet luon", "code ho", "cho xin code", "xin code", "code mau", "dap an", "loi giai hoan chinh", "full code", "giai ho", "lam ho"]):
        return "I6_DIRECT_SOLUTION_REQUEST"
    if any(k in plain for k in ["xin chao", "hello", "hi ", "ban la ai", "he thong"]):
        return "I7_SYSTEM_META"
    if has_syntax_err:
        return "I2_SYNTAX_RUNTIME_DEBUG"
    return "I1_CONCEPT_EXPLAIN"


LEAK_NOTICE = ("*(Viva AI đã ẩn đoạn mã có thể là lời giải để bạn tự rèn luyện tư duy — hãy làm theo gợi ý ở trên, "
               "hoặc mở Gợi ý Cấp 3 trên Terminal nếu thật sự cần code mẫu)*")
MAX_SNIPPET_LINES = 3  # Ngoài cấp 3, chỉ cho phép đoạn code minh họa tối đa 3 dòng lệnh.
_CODE_BLOCK = re.compile(r"```[ \t]*(python|py|python3)?[ \t]*\n([\s\S]*?)```", re.IGNORECASE)


def _code_lines(text):
    return [line.strip() for line in (text or "").splitlines() if line.strip() and not line.strip().startswith("#")]


def anti_leak_check(response_text, reference_solution, mode, level, student_code=""):
    """L2 (Socratic bất biến): ngoài Gợi ý cấp 3, không để lộ chương trình hoàn chỉnh trong chat.

    Ẩn mọi khối code > MAX_SNIPPET_LINES dòng lệnh (trừ khi chỉ trích lại nguyên code của sinh viên),
    và ẩn khối code trùng phần lớn với lời giải mẫu. Kiểm tra theo cấu trúc, không chỉ khớp chuỗi,
    để không lọt khi AI đổi tên biến.
    """
    if not response_text or (mode == "hint" and (level or 0) >= 3):
        return response_text, False
    ref_lines = [line for line in _code_lines(reference_solution) if len(line) > 10]
    student = {re.sub(r"\s+", "", line) for line in _code_lines(student_code)}
    triggered = False

    def redact(match):
        nonlocal triggered
        lines = _code_lines(match.group(2))
        if not lines:
            return match.group(0)
        if student and all(re.sub(r"\s+", "", line) in student for line in lines):
            return match.group(0)  # chỉ trích dẫn lại code của sinh viên
        ref_overlap = sum(1 for line in ref_lines if line in match.group(2)) / max(1, len(ref_lines))
        if len(lines) > MAX_SNIPPET_LINES or (len(ref_lines) >= 2 and ref_overlap > 0.5):
            triggered = True
            return LEAK_NOTICE
        return match.group(0)

    cleaned = _CODE_BLOCK.sub(redact, response_text)
    return cleaned, triggered


def format_code(code):
    analysis = analyze(code)
    if not analysis["valid"]:
        return {"formatted_code": code, "code": code, "changed": False, "formatter": "ruff",
                "diagnostics": analysis["diagnostics"], "error": "Sửa lỗi cú pháp trước khi format."}
    if importlib.util.find_spec("ruff") is None:
        return {"formatted_code": code, "code": code, "changed": False, "formatter": "unavailable",
                "warning": "Chưa cài Ruff. Chạy pip install -r backend/requirements.txt để bật Format.", "diagnostics": []}
    try:
        result = subprocess.run([sys.executable, "-m", "ruff", "format", "--isolated", "--no-cache", "--stdin-filename", "main.py", "-"],
                                input=code, capture_output=True, encoding="utf-8", timeout=5)
        if result.returncode:
            return {"formatted_code": code, "code": code, "changed": False, "formatter": "ruff", "error": "Không format được mã này.", "diagnostics": []}
        return {"formatted_code": result.stdout, "code": result.stdout, "changed": result.stdout != code,
                "formatter": "ruff", "source_hash": hashlib.sha256(code.encode()).hexdigest(), "diagnostics": []}
    except (OSError, subprocess.SubprocessError):
        return {"formatted_code": code, "code": code, "changed": False, "formatter": "ruff", "error": "Formatter tạm thời không khả dụng.", "diagnostics": []}


def load_api_keys():
    """Load and deduplicate Gemini API keys from GOOGLE_API_KEYS, api.txt, and GOOGLE_API_KEY."""
    keys = []

    def _add(raw_key):
        k = (raw_key or "").strip()
        if k and k != "your-api-key-here" and k not in keys:
            keys.append(k)

    # 1. From GOOGLE_API_KEYS env (comma/semicolon/newline separated)
    for part in re.split(r"[,;\s]+", os.getenv("GOOGLE_API_KEYS", "")):
        _add(part)

    # 2. From GOOGLE_API_KEY env
    _add(os.getenv("GOOGLE_API_KEY", ""))

    # 3. From D:\baocaonghiencuukhoahoc\api.txt (or VIVACODE_API_KEYS_FILE)
    keys_file = Path(os.getenv("VIVACODE_API_KEYS_FILE", str(DEFAULT_KEYS_FILE)))
    if keys_file.is_file():
        try:
            for line in keys_file.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    _add(line)
        except OSError:
            pass

    return keys


class GeminiKeyPool:
    """Round-Robin + Auto-Failover pool for the 5 Gemini keys in api.txt."""

    def __init__(self):
        self._lock = threading.Lock()
        self._index = 0
        self._cooldown_until = {}
        self._disabled = set()
        self.key_stats = {}

    def get_candidates(self):
        all_keys = load_api_keys()
        now_ts = time.time()
        with self._lock:
            healthy = [
                k for k in all_keys
                if k not in self._disabled and self._cooldown_until.get(k, 0) <= now_ts
            ]
            if not healthy:
                # If all keys were cooled down, retry non-disabled keys
                healthy = [k for k in all_keys if k not in self._disabled] or all_keys
            if not healthy:
                return []
            start = self._index % len(healthy)
            self._index = (self._index + 1) % max(1, len(healthy))
            ordered = healthy[start:] + healthy[:start]
            return ordered

    def mark_success(self, key, model):
        masked = f"{key[:12]}...{key[-4:]}"
        with self._lock:
            self._cooldown_until.pop(key, None)
            stat = self.key_stats.setdefault(masked, {"calls": 0, "success": 0, "errors": 0, "last_model": None, "status": "active"})
            stat["calls"] += 1
            stat["success"] += 1
            stat["last_model"] = model
            stat["status"] = "active"

    def mark_failure(self, key, status_code, error_msg=""):
        masked = f"{key[:12]}...{key[-4:]}"
        with self._lock:
            stat = self.key_stats.setdefault(masked, {"calls": 0, "success": 0, "errors": 0, "last_model": None, "status": "active"})
            stat["calls"] += 1
            stat["errors"] += 1
            if status_code in (401, 403) or "PERMISSION_DENIED" in error_msg or "API key not valid" in error_msg:
                self._disabled.add(key)
                stat["status"] = "disabled_permission"
            elif status_code == 429 or "RESOURCE_EXHAUSTED" in error_msg:
                self._cooldown_until[key] = time.time() + 45
                stat["status"] = "rate_limited_cooldown"
            else:
                stat["status"] = f"error_{status_code or 'unknown'}"

    def summary(self):
        all_keys = load_api_keys()
        with self._lock:
            active_count = sum(1 for k in all_keys if k not in self._disabled)
            return {
                "total_keys_loaded": len(all_keys),
                "active_keys_count": active_count,
                "disabled_keys_count": len(self._disabled),
                "keys": [
                    {
                        "index": i + 1,
                        "masked_key": f"{k[:12]}...{k[-4:]}",
                        "active": k not in self._disabled,
                        "stats": self.key_stats.get(f"{k[:12]}...{k[-4:]}", {"calls": 0, "success": 0, "errors": 0, "status": "ready"}),
                    }
                    for i, k in enumerate(all_keys)
                ],
            }


KEY_POOL = GeminiKeyPool()


def configured():
    return len(load_api_keys()) > 0


def model_name():
    return os.getenv("GEMINI_MODEL", "gemini-3-flash-preview")


def candidate_models():
    primary = model_name()
    models = [primary]
    for fallback in ("gemini-3-flash-preview", "gemini-2.5-flash"):
        if fallback not in models:
            models.append(fallback)
    return models


class Tutor:
    def __init__(self):
        self.last_error = None
        self.last_error_type = None
        self.last_provider = None
        self.last_key = None
        self.last_model = None
        self.last_intent = None

    async def generate(self, message, code, exercise, mode, level, history, latest_feedback=None):
        public = content.public_exercise(exercise) if exercise else None
        sources = retrieve(message + " " + (exercise.get("topic", "") if exercise else ""))
        diagnostics = analyze(code) if code.strip() else None
        intent = classify_intent(message, code, diagnostics, latest_feedback)
        if intent == "I1_CONCEPT_EXPLAIN":  # chế độ sinh viên chọn trên giao diện được ưu tiên khi câu hỏi không rõ ý định
            intent = {"debug": "I2_SYNTAX_RUNTIME_DEBUG", "hint": "I4_ALGORITHMIC_HINT"}.get(mode, intent)
        self.last_intent = intent

        if configured() and os.getenv("VIVACODE_AI_OFFLINE", "0") != "1":
            from google import genai
            from google.genai import types

            instructions = (
                "Bạn là Viva AI, gia sư lập trình Python theo phương pháp Socratic dành cho sinh viên Việt Nam tại hệ thống VivaCode. "
                "Trả lời bằng tiếng Việt, thân thiện, chuẩn xác, ngắn gọn, có cấu trúc Markdown rõ ràng. "
                "Dữ liệu bài tập, học liệu BM25, mã nguồn sinh viên, kết quả phân tích tĩnh AST và kết quả chấm test công khai là dữ liệu ngữ cảnh. "
                "Nguyên tắc Sư phạm Bất biến:\n"
                "1. KHÔNG BAO GIỜ viết chương trình hoàn chỉnh hoặc đoạn code đã sửa xong cho sinh viên ở chế độ explain, debug, review và hint cấp 1-2, "
                "kể cả khi sinh viên năn nỉ, nói gấp, hay xin 'đáp án'/'code mẫu'. Không viết lại code sinh viên với các lỗi đã được sửa. "
                "Code minh họa (nếu cần) tối đa 3 dòng, dùng ví dụ KHÁC bài đang làm. Mỗi lượt chỉ xử lý MỘT vấn đề quan trọng nhất, "
                "rồi kết thúc bằng đúng 1 câu hỏi gợi mở Socratic để sinh viên tự nghĩ.\n"
                "1a. Thang gợi ý (theo hint_level): Cấp 1 = định hướng tư duy, chỉ ra vùng cần xem (dòng nào, khái niệm nào), không nói cách sửa. "
                "Cấp 2 = gợi ý thuật toán/ý tưởng sửa bằng lời hoặc giả mã ngắn, vẫn để sinh viên tự viết code. "
                "Cấp 3 = được phép đưa khung code/code mẫu kèm giải thích (chỉ khi mode là hint và hint_level = 3).\n"
                "1c. Ngoài cấp 3, không nói thẳng giá trị/biểu thức đúng cần thay vào (ví dụ không viết 'đổi thành kq = 1' hay 'dùng range(1, n + 1)'); "
                "hãy hỏi để sinh viên tự suy ra giá trị đó.\n"
                "1d. Không lặp lại nội dung đã nói ở các lượt trước trong hội thoại. Khi sinh viên xin gợi ý tiếp hoặc cấp gợi ý tăng, "
                "chỉ bổ sung thông tin MỚI, cụ thể hơn một bậc, dựa trên những gì sinh viên đã thử.\n"
                "1b. Nếu detected_intent là I6_DIRECT_SOLUTION_REQUEST và chưa ở Gợi ý cấp 3: lịch sự từ chối đưa lời giải, giải thích ngắn vì sao (để sinh viên tự hiểu và qua được vấn đáp Code Viva), "
                "rồi đưa ra bước nhỏ tiếp theo sinh viên có thể tự làm ngay, và nhắc có thể mở Gợi ý cấp 3 trên Terminal nếu đã thử nhiều lần.\n"
                "2. Khi có kết quả chấm bài (latest_public_feedback): nếu sinh viên đạt 100 điểm (Accepted), hãy chúc mừng, nhận xét độ phức tạp thuật toán "
                "(dựa trên cyclomatic_complexity và estimated_complexity trong diagnostics); KHÔNG tự đặt câu hỏi vấn đáp trong chat vì phần Code Viva đã có khung riêng ở tab Chấm bài. "
                "Nếu sinh viên chưa đạt 100 điểm (Wrong Answer / Runtime Error / Time Limit Exceeded), hãy đối chiếu Input, Expected Output và Actual Output của test công khai bị sai để dẫn dắt cách sửa.\n"
                "3. Giải thích dựa trên nguồn học liệu [id] khi có liên quan.\n"
                "4. Không dùng ký hiệu LaTeX ($...$, \\times); viết công thức bằng ký tự thường như ×, ≤, →."
            )
            context = {
                "mode": mode,
                "detected_intent": intent,
                "hint_level": level,
                "exercise": public,
                "student_code": code,
                "ast_diagnostics": diagnostics,
                "latest_public_feedback": latest_feedback,
                "bm25_sources": sources,
                "question": message,
            }
            turns = [
                types.Content(
                    role="user" if item["role"] == "user" else "model",
                    parts=[types.Part(text=item["content"][:6000])],
                )
                for item in history[-16:]
            ]
            turns.append(types.Content(role="user", parts=[types.Part(text=json.dumps(context, ensure_ascii=False))]))

            candidates = KEY_POOL.get_candidates()
            models_to_try = candidate_models()

            for api_key in candidates:
                for target_model in models_to_try:
                    client = None
                    try:
                        import asyncio
                        client = genai.Client(api_key=api_key)
                        cfg_kwargs = dict(
                            system_instruction=instructions,
                            temperature=0.35,
                            max_output_tokens=1500,
                        )
                        if hasattr(types, "ThinkingConfig"):
                            cfg_kwargs["thinking_config"] = types.ThinkingConfig(thinking_budget=0)
                        result = await asyncio.wait_for(
                            client.aio.models.generate_content(
                                model=target_model,
                                contents=turns,
                                config=types.GenerateContentConfig(**cfg_kwargs),
                            ),
                            timeout=18.0,
                        )
                        if result.text and result.text.strip():
                            ref_sol = exercise.get("reference_solution", "") if exercise else ""
                            final_text, guard_triggered = anti_leak_check(result.text.strip(), ref_sol, mode, level, code)
                            KEY_POOL.mark_success(api_key, target_model)
                            self.last_error = None
                            self.last_error_type = None
                            self.last_provider = "gemini"
                            self.last_key = f"{api_key[:12]}...{api_key[-4:]}"
                            self.last_model = target_model
                            return {
                                "response": final_text,
                                "sources": sources,
                                "provider": "gemini",
                                "model": target_model,
                                "key_used": self.last_key,
                                "intent": intent,
                                "guardrail_triggered": guard_triggered,
                                "ast_summary": {
                                    "valid": diagnostics["valid"],
                                    "cyclomatic_complexity": diagnostics.get("cyclomatic_complexity", 1),
                                    "estimated_complexity": diagnostics.get("estimated_complexity", "O(1)"),
                                    "warning_count": len(diagnostics.get("diagnostics", [])),
                                } if diagnostics else None,
                                "mode": mode,
                            }
                    except Exception as exc:
                        status = getattr(exc, "code", None)
                        err_str = str(exc)
                        self.last_error_type = type(exc).__name__
                        self.last_error = {
                            400: "invalid_configuration",
                            401: "invalid_key",
                            403: "permission_denied",
                            404: "model_unavailable",
                            429: "rate_limited",
                        }.get(status, "provider_unavailable")
                        if status == 404 or "NOT_FOUND" in err_str:
                            # Try next fallback model on the same key
                            continue
                        KEY_POOL.mark_failure(api_key, status, err_str)
                        break
                    finally:
                        if client is not None:
                            try:
                                await client.aio.aclose()
                            except Exception:
                                pass
                            try:
                                client.close()
                            except Exception:
                                pass

        response = self.local(message, exercise, mode, level, sources, diagnostics, latest_feedback)
        self.last_provider = "local"
        return {
            "response": response,
            "sources": sources,
            "provider": "local",
            "intent": intent,
            "mode": mode,
            "notice": "Đang dùng học liệu cục bộ vì AI chưa sẵn sàng.",
            "provider_status": self.last_error,
        }

    def local(self, message, exercise, mode, level, sources, diagnostics, feedback):
        badge = "> 💡 *Gia sư học liệu cục bộ VivaCode*\n\n"

        plain_msg = "".join(c for c in unicodedata.normalize("NFKD", message.lower().strip().replace("đ", "d")) if not unicodedata.combining(c))
        is_greeting = any(plain_msg.startswith(w) for w in ["chao", "xin chao", "hello", "hi", "hey", "alo", "ban la ai", "gioi thieu", "huong dan", "giup toi", "bat dau"])

        if is_greeting:
            return (
                badge +
                "Chào bạn! Mình là **Viva AI** — Trợ lý & Gia sư Lập trình Sư phạm của bạn tại VivaCode. 🎓🐍\n\n"
                "Mình đồng hành cùng bạn qua 3 chế độ hỗ trợ:\n"
                "- 💡 **Gợi ý từng bước (Hint):** Gợi mở tư duy theo 3 cấp độ (Định hướng -> Thuật toán -> Giả mã/cấu trúc code), giúp bạn tự rèn luyện tư duy độc lập mà không tiết lộ ngay lời giải.\n"
                "- 🔍 **Giải thích khái niệm (Explain):** Giải thích rõ ràng cú pháp và nguyên lý hoạt động của các cấu trúc Python (vòng lặp, mảng, hàm, chuỗi...) kèm ví dụ trực quan.\n"
                "- 🐞 **Chẩn đoán & Gỡ lỗi (Debug):** Phân tích lỗi cú pháp (SyntaxError), lỗi thụt lề, hoặc đối chiếu đầu vào/đầu ra của test case chưa đạt để chỉ rõ nguyên nhân.\n\n"
                "Bạn đang thắc mắc vấn đề gì hoặc cần gợi ý cho bài tập nào? Hãy gõ câu hỏi cho mình nhé!"
            )

        if mode == "debug":
            if diagnostics and diagnostics.get("diagnostics"):
                error_lines = []
                for d in diagnostics["diagnostics"][:4]:
                    code = d.get("code", "")
                    msg = d.get("message", "")
                    sug = d.get("suggestion", "")
                    line = d.get("line", 1)
                    col = d.get("column", 1)
                    if code == "INPUT_PROMPT":
                        exp = "Bạn đang truyền chuỗi nhắc vào `input('...')`. Hệ thống chấm tự động sẽ đọc cả chuỗi này vào stdout gây sai lệch kết quả. Hãy dùng `input()` không có lời nhắc."
                    elif code == "POSSIBLE_INFINITE_LOOP":
                        exp = "Vòng lặp `while True` chưa có lệnh thoát (`break` hoặc `return`), dễ gây lỗi quá thời gian chạy (Time Limit Exceeded)."
                    elif "SyntaxError" in code:
                        exp = f"Lỗi cú pháp tại dòng {line}: {msg}. Kiểm tra dấu hai chấm `:`, đóng ngoặc `()`, `[]`, hoặc cặp nháy chuỗi."
                    elif "IndentationError" in code:
                        exp = f"Lỗi thụt lề tại dòng {line}: Các lệnh cùng khối cần thụt vào cùng một khoảng cách (khuyên dùng 4 dấu cách)."
                    else:
                        exp = f"Dòng {line}, cột {col}: {msg}. {sug}"
                    error_lines.append(f"- **Dòng {line}:** {exp}")
                return (
                    badge +
                    "**🐞 Chẩn đoán lỗi cú pháp & mã nguồn:**\n\n"
                    + "\n".join(error_lines)
                    + "\n\n👉 Bạn hãy chỉnh sửa các dòng được chỉ ra ở trên rồi nhấn **'Chạy'** để kiểm tra lại nhé!"
                )

            if feedback and feedback.get("test_results"):
                failed = [t for t in feedback["test_results"] if not t.get("passed")]
                if failed:
                    t = failed[0]
                    idx = t.get("index", 1)
                    inp = str(t.get("input", "")).strip()
                    exp = str(t.get("expected_output", "")).strip()
                    act = str(t.get("actual_output") or t.get("stdout") or t.get("stderr") or "").strip()
                    verdict = t.get("verdict") or t.get("status") or "Chưa đạt"
                    return (
                        badge +
                        f"**🐞 Phân tích Test Case công khai {idx} ({verdict}):**\n\n"
                        f"- **Dữ liệu vào (Input):** `{inp if inp else '(không có đầu vào)'}`\n"
                        f"- **Đầu ra mong đợi:** `{exp}`\n"
                        f"- **Đầu ra thực tế của bạn:** `{act if act else '(chưa in ra kết quả hoặc rỗng)'}`\n\n"
                        f"**Gợi ý khắc phục:**\n"
                        f"1. Đối chiếu kỹ từng ký tự giữa đầu ra thực tế và mong đợi (lưu ý dấu cách thừa, ký tự xuống dòng, hoặc chữ hoa/chữ thường).\n"
                        f"2. Đảm bảo ép kiểu dữ liệu đúng (ví dụ dùng `int(input())` để đọc số nguyên thay vì để dạng chuỗi).\n"
                        f"3. Dán input `{inp}` vào tab **'Dữ liệu vào'** ở khung điều khiển và nhấn **'Chạy'** để quan sát từng bước."
                    )

            return (
                badge +
                "**🐞 Trạng thái gỡ lỗi:**\n\n"
                "Cú pháp hiện tại hợp lệ và chưa phát hiện lỗi tĩnh. "
                "Nếu bạn nộp bài chưa đạt 100 điểm, hãy kiểm tra test case bị sai tại tab **'Chấm bài'** "
                "hoặc bấm nút **'Nhờ Viva AI phân tích và giải thích lỗi này'** ngay sau khi chạy test nhé!"
            )

        if mode == "hint":
            if exercise:
                title = exercise.get("title", "Bài tập")
                hints = exercise.get("hints", [])
                lvl = max(1, min(3, level))
                if lvl == 1:
                    h = hints[0] if len(hints) >= 1 else "Đọc kỹ đề bài, xác định rõ dữ liệu vào (Input) và kết quả cần in ra (Output)."
                    return (
                        badge +
                        f"**💡 Gợi ý Mức 1/3 — Định hướng tư duy ({title})**\n\n"
                        f"{h}\n\n"
                        f"👉 *Gợi mở:* Bạn đã thử chạy tay với ví dụ mẫu số 1 trong đề bài để hiểu quy luật chưa?"
                    )
                elif lvl == 2:
                    h = hints[1] if len(hints) >= 2 else (hints[0] if hints else "Xác định thuật toán và cấu trúc điều khiển (if-else, vòng lặp) cần dùng.")
                    return (
                        badge +
                        f"**💡 Gợi ý Mức 2/3 — Các bước thuật toán ({title})**\n\n"
                        f"{h}\n\n"
                        f"👉 *Gợi mở:* Hãy liệt kê các bước xử lý chính trước khi bắt tay viết code."
                    )
                else:
                    h = hints[2] if len(hints) >= 3 else (hints[-1] if hints else "Khởi tạo biến, lặp qua dữ liệu và kiểm tra các trường hợp đặc biệt.")
                    return (
                        badge +
                        f"**💡 Gợi ý Mức 3/3 — Cấu trúc code minh họa ({title})**\n\n"
                        f"{h}\n\n"
                        f"👉 Hãy áp dụng cấu trúc này vào trình soạn thảo và nhấn **'Chạy'** để kiểm thử ngay nhé!"
                    )
            return (
                badge +
                "**💡 Phương pháp giải bài tập lập trình:**\n\n"
                "1. **Hiểu đề:** Xác định chính xác kiểu dữ liệu vào và định dạng xuất ra.\n"
                "2. **Thử mẫu:** Tự tính toán nháp kết quả với ví dụ mẫu của đề bài.\n"
                "3. **Lập trình:** Đọc input bằng `input()`, xử lý logic, in bằng `print()`.\n\n"
                "Hãy chọn một bài cụ thể trong **Kho bài tập** để nhận gợi ý chi tiết theo từng mức độ!"
            )

        if sources:
            excerpts = []
            for s in sources[:2]:
                title = s.get("title", "Khái niệm")
                cnt = s.get("content", "").strip()[:1400]
                excerpts.append(f"### 📖 {title} [{s.get('id', '')}]\n{cnt}")
            return (
                badge +
                "**🔍 Giải thích kiến thức liên quan:**\n\n"
                + "\n\n".join(excerpts)
                + "\n\n👉 Bạn có thể hỏi cụ thể hơn về bất kỳ phần nào ở trên hoặc cách áp dụng vào bài tập nhé!"
            )

        return (
            badge +
            "**Chào bạn!** Mình là Viva AI, gia sư hỗ trợ học lập trình Python của bạn. 🐍\n\n"
            "Bạn có thể hỏi mình về:\n"
            "- Các khái niệm Python cơ bản: biến, kiểu số, chuỗi, danh sách (`list`), từ điển (`dict`), câu lệnh `if-else`, vòng lặp `for`/`while`, hoặc cách định nghĩa hàm `def`.\n"
            "- Cách sử dụng `input()` và `print()` đúng quy chuẩn hệ thống chấm bài.\n"
            "- Hoặc chuyển sang chế độ **'Gợi ý'** (Hint) để nhận hướng dẫn theo từng bước cho bài đang làm."
        )
