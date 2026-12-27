/** Same-origin client. Vite proxies /api to FastAPI. */
const API_BASE = (import.meta.env.VITE_API_URL || "").replace(/\/$/, "");
let sessionRequest: Promise<void> | null = null;
let ownerId = "";
export interface ExerciseExample {
  input: string;
  output: string;
  explanation?: string;
}
export interface Exercise {
  id: string; title: string; topic: string; difficulty: string; description: string; tags: string[];
  starter_code?: string; constraints?: string[] | string;
  input_format?: string; output_format?: string;
  examples?: ExerciseExample[];
  test_cases?: { input: string; expected_output: string; public?: boolean }[];
  status?: string; best_score?: number | null; test_count?: number; version?: number; hints?: string[]; time_limit?: number;
}
export interface Lesson { id: string; title: string; chapter: string; order: number; summary: string; content?: string; completed?: boolean; exercise_ids?: string[] }
export interface SubGoal { id: string; title: string; difficulty: "Dễ" | "Trung bình" | "Khó"; status: "completed" | "in_progress" | "locked" | "available"; description: string; exercise_id?: string; lesson_id?: string }
export interface LearningPathChapter { id: string; title: string; progress: number; sub_goals: SubGoal[] }
export interface UserProgress {
  profile: { name: string; department: string; level: number; xp: number;
    stats: { exercises_completed: number; study_hours: number; documents_read: number; streak_days: number };
    skills: { name: string; progress: number }[];
    completed_exercises: { id?: string; title: string; difficulty: string; completed_date: string; best_score?: number }[];
    weaknesses: { topic: string; detail: string }[] };
  recent_activity?: { action?: string; title?: string; detail?: string; created_at?: string; type?: string }[];
  overall_progress?: number;
}
export interface Source { id?: string; title: string; content?: string; url?: string; source_url?: string }
export interface ChatMessage { id?: string; role: "user" | "assistant"; content: string; sources?: Source[]; provider?: string; created_at?: string; mode?: string }
export interface ChatResponse { response: string; conversation_id: string; sources: Source[]; provider: string; mode?: string; intent?: string; agents_invoked?: string[] }
export interface Draft { code: string; filename: string; stdin_input: string; revision: number; updated_at?: string }
export interface TestResult { index?: number; id?: string; public?: boolean; passed?: boolean; status?: string; input?: string; expected_output?: string; actual_output?: string; stdout?: string; stderr?: string; time_ms?: number; elapsed_ms?: number; verdict?: string }
export interface ExecutionJob {
  id: string; submission_id?: string; type?: string;
  status: "queued" | "running" | "cancelling" | "completed" | "cancelled" | "system_error";
  code_hash?: string; code?: string; stdout?: string; stderr?: string; exit_code?: number;
  score: number | null; passed?: number; total?: number; verdict?: string;
  test_results?: TestResult[]; hidden_summary?: { passed: number; total: number };
  duration_ms?: number; elapsed_ms?: number; created_at?: string; error?: string;
  multi_judge?: MultiJudge;
}
export interface Submission extends ExecutionJob { exercise_id?: string; exercise_version?: number }
export interface Health { status: string; runner: { available: boolean; engine?: string; message?: string }; ai: { configured: boolean; model?: string }; [key: string]: unknown }
export interface QuizQuestion { id: string; question: string; options: string[] }
export interface Quiz { lesson_id: string; questions: QuizQuestion[] }
export interface QuizResult { score: number; correct: number; total: number; results: { question_id: string; correct: boolean; correct_answer: number; explanation: string }[] }
export interface ExerciseHintGuide {
  exercise_id: string;
  title: string;
  topic: string;
  difficulty: string;
  tags: string[];
  level_1: { title: string; summary: string; details: string[] };
  level_2: { title: string; summary: string; edge_case_tip: string; steps: string[] };
  level_3: { title: string; summary: string; sample_code: string; raw_code: string; sample_stdin: string; expected_output: string };
}

async function responseError(response: Response) {
  let message = "Yêu cầu chưa thực hiện được. Vui lòng thử lại.";
  try {
    const body = await response.json();
    if (typeof body.detail === "string") message = body.detail;
    else if (Array.isArray(body.detail)) message = body.detail.map((d: { msg?: string }) => d.msg).join("; ");
    else if (body.message) message = body.message;
  } catch { /* Keep a useful fallback for upstream errors. */ }
  return Object.assign(new Error(message), { status: response.status });
}
export async function ensureSession(): Promise<void> {
  if (!sessionRequest) sessionRequest = (async () => {
    const controller = new AbortController();
    const timer = window.setTimeout(() => controller.abort(), 12000);
    try {
      const res = await fetch(`${API_BASE}/api/sessions`, { method: "POST", credentials: "include", signal: controller.signal });
      if (!res.ok) throw await responseError(res);
      const data = await res.json();
      ownerId = String(data.learner_id || data.user_id || data.id || "current");
    } catch (error) {
      sessionRequest = null;
      if (error instanceof TypeError || (error instanceof DOMException && error.name === "AbortError")) throw new Error("Chưa kết nối được máy chủ VivaCode. Hãy kiểm tra backend và thử lại.");
      throw error;
    } finally { window.clearTimeout(timer); }
  })();
  return sessionRequest;
}
export function getSessionScope() { return ownerId; }
export async function apiFetch<T>(path: string, options: RequestInit = {}): Promise<T> {
  await ensureSession();
  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), path.includes("/chat") ? 90000 : 30000);
  try {
    const res = await fetch(`${API_BASE}${path}`, { ...options, credentials: "include", signal: options.signal || controller.signal, headers: { "Content-Type": "application/json", ...options.headers } });
    if (!res.ok) throw await responseError(res);
    return res.json();
  } catch (error) {
    if (error instanceof TypeError) throw new Error("Mất kết nối máy chủ. Bản nháp trên máy này vẫn được giữ.");
    if (error instanceof DOMException && error.name === "AbortError") throw new Error("Yêu cầu mất nhiều thời gian. Bạn có thể thử lại.");
    throw error;
  } finally { window.clearTimeout(timer); }
}
const post = <T>(path: string, body: unknown = {}) => apiFetch<T>(path, { method: "POST", body: JSON.stringify(body) });
const safeId = (id: string) => encodeURIComponent(id);
export function fetchExercises(topic?: string | Record<string, string>, difficulty?: string) {
  const params = new URLSearchParams(typeof topic === "object" ? topic : {});
  if (typeof topic === "string" && topic) params.set("topic", topic);
  if (difficulty) params.set("difficulty", difficulty);
  return apiFetch<Exercise[]>(`/api/exercises${params.toString() ? `?${params}` : ""}`);
}
export const fetchExercise = (id: string) => apiFetch<Exercise>(`/api/exercises/${safeId(id)}`);
export const fetchExerciseHintGuide = (id: string) => apiFetch<ExerciseHintGuide>(`/api/exercises/${safeId(id)}/hint-guide`);
export const fetchDraft = (id: string) => apiFetch<Draft>(`/api/exercises/${safeId(id)}/draft`);
export const saveDraft = (id: string, draft: Draft) => apiFetch<Draft>(`/api/exercises/${safeId(id)}/draft`, { method: "PUT", body: JSON.stringify(draft) });
export const fetchHealth = () => apiFetch<Health>("/api/health");
export const startRun = (code: string, stdin_input: string, exercise_id?: string) => post<ExecutionJob>("/api/runs", { code, stdin_input, exercise_id });
export const fetchJob = (id: string) => apiFetch<ExecutionJob>(`/api/jobs/${safeId(id)}`);
export const cancelJob = (id: string) => post<ExecutionJob>(`/api/jobs/${safeId(id)}/cancel`);
export const submitCode = (id: string, code: string, idempotency_key: string) => post<ExecutionJob>(`/api/exercises/${safeId(id)}/submissions`, { code, idempotency_key });
export const fetchSubmissions = (id: string) => apiFetch<Submission[]>(`/api/exercises/${safeId(id)}/submissions`);
export const fetchSubmission = (id: string) => apiFetch<Submission>(`/api/submissions/${safeId(id)}`);
export const formatCode = (code: string) => post<{ code?: string; formatted_code?: string; error?: string }>("/api/code/format", { code });
export const analyzeCode = (code: string) => post<{ diagnostics: { line?: number; message: string; severity?: string }[] }>("/api/code/analyze", { code });
export const sendTutorMessage = (body: { message: string; code?: string; exercise_id?: string; conversation_id?: string; mode?: string; hint_level?: number; request_id?: string }) => post<ChatResponse>("/api/chat", body);
export const fetchConversations = (id?: string) => apiFetch<{ id: string; title?: string }[]>(id ? `/api/conversations?exercise_id=${safeId(id)}` : "/api/conversations");
export const fetchMessages = (id: string) => apiFetch<ChatMessage[]>(`/api/conversations/${safeId(id)}/messages`);
export const fetchLessons = () => apiFetch<Lesson[]>("/api/lessons");
export const fetchLesson = (id: string) => apiFetch<Lesson>(`/api/lessons/${safeId(id)}`);
export const fetchQuiz = (id: string) => apiFetch<Quiz>(`/api/lessons/${safeId(id)}/quiz`);
export const submitQuiz = (id: string, answers: number[]) => post<QuizResult>(`/api/quizzes/${safeId(id)}/attempts`, { answers });
export const fetchProgress = () => apiFetch<UserProgress>("/api/progress");
export const fetchLearningPath = () => apiFetch<{ agent?: string; path: LearningPathChapter[] }>("/api/learning-path");
export const fetchRecommendation = () => apiFetch<{ recommendation: { chapter: string; topic: string; difficulty: string; description: string; exercise_id?: string } }>("/api/learning-path/recommend");
export const getProgressExportUrl = () => `${API_BASE}/api/progress/export`;

// ---------- Hội đồng 3 giám khảo + Code Viva (README Mục 9, Luật L5) ----------
export interface MultiJudge {
  levels: { j1_execution: number; j2_structure: number; j3_viva: number | null };
  c_hint: number; max_hint_level: number; total_score_10: number | null;
  ci_low: number; ci_high: number; comprehension_gap_flag: boolean; needs_teacher_review: boolean;
  viva_required?: boolean; j2_detail?: { checks: { name: string; ok: boolean }[] }; error?: string;
}
export interface Viva {
  id: string; submission_id: string; exercise_id: string; status: "pending" | "graded"; provider: string;
  questions: { index: number; question: string; focus?: string }[];
  answers: string[] | null;
  result: { per_question: { level: number; feedback: string }[]; j3_level: number; grader: string; multi_judge: MultiJudge } | null;
}
export const startViva = (submissionId: string) => post<Viva>(`/api/submissions/${safeId(submissionId)}/viva`, {});
export const answerViva = (vivaId: string, answers: string[]) => post<Viva>(`/api/vivas/${safeId(vivaId)}/answers`, { answers });
export const recordHint = (exerciseId: string, level: number) => post<{ max_hint_level: number; c_hint: number }>(`/api/exercises/${safeId(exerciseId)}/hints/${level}`, {});
