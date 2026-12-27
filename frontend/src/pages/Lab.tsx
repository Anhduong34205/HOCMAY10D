import { useEffect, useMemo, useRef, useState } from "react";
import { Link, useNavigate, useSearchParams } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { useTheme } from "next-themes";
import CodeMirror from "@uiw/react-codemirror";
import { indentLess, indentMore, redo, toggleComment, undo } from "@codemirror/commands";
import { openSearchPanel } from "@codemirror/search";
import type { EditorView } from "@codemirror/view";
import { python } from "@codemirror/lang-python";
import { oneDark } from "@codemirror/theme-one-dark";
import {
  ArrowDownLeft,
  ArrowLeft,
  ArrowUpRight,
  BookOpen,
  Bug,
  Check,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Clock,
  Copy,
  Download,
  FileCode,
  FileText,
  FolderOpen,
  GripHorizontal,
  GripVertical,
  Lightbulb,
  Loader2,
  Play,
  RotateCcw,
  Save,
  Send,
  ShieldAlert,
  Sparkles,
  Square,
  Wand2,
  X,
  Zap
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { ChatPanel } from "@/components/lab/ChatPanel";
import { EditorMenus, type MenuGroup } from "@/components/lab/EditorMenus";
import { LabResults, type OutputTab } from "@/components/lab/LabResults";
import { useLabDraft } from "@/hooks/use-lab-draft";
import * as api from "@/services/apiService";

const running = (job: api.ExecutionJob | null) =>
  !!job && ["queued", "running", "cancelling"].includes(job.status);
const describe = (error: unknown) =>
  error instanceof Error ? error.message : "Thao tác chưa thực hiện được.";

const menus: MenuGroup[] = [
  {
    label: "Tệp",
    items: [
      { id: "open", label: "Mở tệp Python…" },
      { id: "download", label: "Tải code xuống", shortcut: "Ctrl+Shift+S" },
      { id: "save", label: "Lưu bản nháp", shortcut: "Ctrl+S" },
      { id: "reset", label: "Đặt lại bài làm" }
    ]
  },
  {
    label: "Chỉnh sửa",
    items: [
      { id: "undo", label: "Hoàn tác", shortcut: "Ctrl+Z" },
      { id: "redo", label: "Làm lại", shortcut: "Ctrl+Y" },
      { id: "find", label: "Tìm", shortcut: "Ctrl+F" },
      { id: "replace", label: "Tìm và thay thế", shortcut: "Ctrl+H" },
      { id: "select-all", label: "Chọn tất cả", shortcut: "Ctrl+A" }
    ]
  },
  {
    label: "Lựa chọn",
    items: [
      { id: "select-line", label: "Chọn dòng" },
      { id: "duplicate-line", label: "Nhân đôi dòng" },
      { id: "comment", label: "Bật/tắt chú thích", shortcut: "Ctrl+/" },
      { id: "indent", label: "Thụt dòng vào" },
      { id: "outdent", label: "Thụt dòng ra" }
    ]
  },
  {
    label: "Xem",
    items: [
      { id: "problem", label: "Mở đề bài" },
      { id: "code", label: "Mở trình soạn thảo" },
      { id: "ai", label: "Mở trợ lý Viva" }
    ]
  },
  {
    label: "Chạy",
    items: [
      { id: "run", label: "Chạy thử", shortcut: "Ctrl+Enter" },
      { id: "stop", label: "Dừng chương trình" },
      { id: "submit", label: "Nộp chấm điểm" },
      { id: "format", label: "Định dạng code" }
    ]
  },
  {
    label: "Trợ giúp",
    items: [{ id: "shortcuts", label: "Phím tắt" }]
  }
];

export default function Lab() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const id = params.get("exercise");

  useEffect(() => {
    if (!id) {
      const lastId = localStorage.getItem("vivacode_last_exercise") || "ex-py-001";
      navigate(`/lab?exercise=${lastId}`, { replace: true });
    }
  }, [id, navigate]);

  if (!id)
    return (
      <div className="flex h-screen w-full items-center justify-center p-8">
        <div className="flex items-center gap-2.5 text-xs text-muted-foreground font-medium">
          <Loader2 className="h-4 w-4 animate-spin text-primary" />
          <span>Đang khởi tạo không gian thực hành Lab…</span>
        </div>
      </div>
    );
  return <Workspace key={id} id={id} />;
}

function Workspace({ id }: { id: string }) {
  const { resolvedTheme } = useTheme();
  const navigate = useNavigate();
  const client = useQueryClient();
  const exercise = useQuery({ queryKey: ["lab-exercise", id], queryFn: () => api.fetchExercise(id) });
  const history = useQuery({
    queryKey: ["lab-submissions", id],
    queryFn: () => api.fetchSubmissions(id)
  });
  const allExercisesQuery = useQuery({
    queryKey: ["exercises"],
    queryFn: () => api.fetchExercises()
  });
  const hintGuideQuery = useQuery({
    queryKey: ["hint-guide", id],
    queryFn: () => api.fetchExerciseHintGuide(id),
    enabled: Boolean(id)
  });
  const refetchHistory = history.refetch;
  const {
    draft,
    update,
    ready,
    status,
    error: draftError,
    saveNow,
    snapshot
  } = useLabDraft(exercise.data || null);

  useEffect(() => {
    if (id) {
      localStorage.setItem("vivacode_last_exercise", id);
    }
  }, [id]);

  const allExercises = allExercisesQuery.data || [];
  const currentIndex = allExercises.findIndex((item) => item.id === id);
  const prevEx = currentIndex > 0 ? allExercises[currentIndex - 1] : null;
  const nextEx =
    currentIndex >= 0 && currentIndex < allExercises.length - 1
      ? allExercises[currentIndex + 1]
      : null;

  const [job, setJob] = useState<api.ExecutionJob | null>(null);
  const [jobCode, setJobCode] = useState("");
  const [busy, setBusy] = useState(false);
  const lock = useRef(false);
  const [error, setError] = useState("");
  const [tab, setTab] = useState<OutputTab>("input");
  const [panel, setPanel] = useState("code");
  const [leftWidth, setLeftWidth] = useState(36);
  const [consoleHeight, setConsoleHeight] = useState(38);
  const [consoleCollapsed, setConsoleCollapsed] = useState(false);
  const [isChatOpen, setIsChatOpen] = useState(false);
  const [dockedChat, setDockedChat] = useState(true);
  const [isDesktop, setIsDesktop] = useState(() =>
    typeof window !== "undefined" ? window.innerWidth >= 1024 : true
  );
  const [request, setRequest] = useState<{ mode: string; stamp: number }>();

  useEffect(() => {
    const onResize = () => setIsDesktop(window.innerWidth >= 1024);
    window.addEventListener("resize", onResize);
    return () => window.removeEventListener("resize", onResize);
  }, []);
  const [copiedIndex, setCopiedIndex] = useState<number | null>(null);
  const [copiedCode, setCopiedCode] = useState(false);
  const [hintLevel, setHintLevel] = useState<1 | 2 | 3>(1);
  const [showHintLevels, setShowHintLevels] = useState(false);
  const [isTypingSample, setIsTypingSample] = useState(false);

  useEffect(() => {
    setHintLevel(1);
    setIsTypingSample(false);
  }, [id]);

  const retry = useRef<{ code: string; key: string }>();
  const latest = useRef(draft.code);
  latest.current = draft.code;
  const fileInput = useRef<HTMLInputElement>(null);
  const editorView = useRef<EditorView | null>(null);
  const centerColRef = useRef<HTMLElement>(null);
  const mounted = useRef(true);

  useEffect(() => {
    mounted.current = true;
    return () => {
      mounted.current = false;
    };
  }, []);

  const editorExtensions = useMemo(() => [python()], []);

  useEffect(() => {
    if (!running(job)) return;
    let cancelled = false;
    const timer = window.setTimeout(async () => {
      try {
        const next = await api.fetchJob(job!.id);
        if (cancelled) return;
        setJob(next);
        if (!running(next)) {
          // Auto-switch to Errors tab if a plain Run failed with runtime/syntax error
          if (next.type === "run" && (next.stderr || next.error) && !next.stdout) {
            setTab("errors");
          }
          // Nộp bài xong: Viva AI tự động nhận xét kết quả chấm, không cần sinh viên bấm thêm.
          if (next.type === "submission" && next.status === "completed" && next.score != null) {
            setIsChatOpen(true);
            setRequest({ mode: next.score === 100 ? "explain" : "debug", stamp: Date.now() });
          }
          void refetchHistory();
          void client.invalidateQueries({ queryKey: ["progress"] });
          void client.invalidateQueries({ queryKey: ["exercises"] });
          void client.invalidateQueries({ queryKey: ["lab-exercise", id] });
        }
      } catch (e) {
        if (!cancelled) {
          setError(describe(e));
          setJob((previous) => (previous ? { ...previous } : null));
        }
      }
    }, 800);
    return () => {
      cancelled = true;
      window.clearTimeout(timer);
    };
  }, [job, client, id, refetchHistory]);

  async function execute(submit: boolean, customStdin?: string, customCode?: string) {
    if (!ready || lock.current || running(job)) return;
    lock.current = true;
    setBusy(true);
    setError("");
    const code = customCode !== undefined ? customCode : draft.code;
    let stdinToUse = customStdin !== undefined ? customStdin : draft.stdin_input;
    // Ô input trống mà code có input() -> lấy input của ví dụ đầu tiên, tránh EOFError.
    if (!submit && !stdinToUse.trim() && /\binput\s*\(/.test(code) && examplesList[0]?.input) {
      stdinToUse = String(examplesList[0].input);
      customStdin = stdinToUse;
    }
    if (customCode !== undefined || (customStdin !== undefined && customStdin !== draft.stdin_input)) {
      update({
        ...(customCode !== undefined ? { code: customCode } : {}),
        ...(customStdin !== undefined ? { stdin_input: customStdin } : {})
      });
    }
    setConsoleCollapsed(false);
    setTab(submit ? "results" : "output");
    setPanel("code");
    try {
      let next: api.ExecutionJob;
      if (submit) {
        if (!retry.current || retry.current.code !== code) {
          retry.current = { code, key: crypto.randomUUID() };
        }
        next = await api.submitCode(id, code, retry.current.key);
      } else {
        next = await api.startRun(code, stdinToUse, id);
      }
      if (mounted.current) {
        setJobCode(code);
        setJob(next);
      }
    } catch (e) {
      if (mounted.current) setError(describe(e));
    } finally {
      lock.current = false;
      if (mounted.current) setBusy(false);
    }
  }

  async function format() {
    if (!ready || lock.current) return;
    lock.current = true;
    setBusy(true);
    setError("");
    const code = draft.code;
    try {
      const result = await api.formatCode(code);
      if (!mounted.current) return;
      if (result.error) throw new Error(result.error);
      if (latest.current !== code)
        throw new Error("Code đã thay đổi. Hãy định dạng lại bản mới.");
      const formatted = result.formatted_code ?? result.code;
      if (formatted === undefined) throw new Error("Chưa nhận được code đã định dạng.");
      update({ code: formatted });
    } catch (e) {
      if (mounted.current) setError(describe(e));
    } finally {
      lock.current = false;
      if (mounted.current) setBusy(false);
    }
  }

  function download() {
    const url = URL.createObjectURL(
      new Blob([draft.code], { type: "text/x-python;charset=utf-8" })
    );
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = draft.filename;
    anchor.click();
    window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  const ask = (mode = "debug") => {
    setIsChatOpen(true);
    setRequest({ mode, stamp: Date.now() });
  };

  // Ghi nhận cấp gợi ý đã mở trên Terminal (dùng cho hệ số tự lực C_hint khi chấm đa giám khảo).
  useEffect(() => {
    if (tab === "hints" && id) void api.recordHint(id, hintLevel).catch(() => undefined);
  }, [tab, hintLevel, id]);

  const openHintInTerminal = (lvl: 1 | 2 | 3) => {
    setHintLevel(lvl);
    setConsoleCollapsed(false);
    setTab("hints");
    setPanel("code");
  };

  const handleInsertSampleCode = (sampleCode: string) => {
    if (!sampleCode) return;
    snapshot();
    update({ code: sampleCode });
  };

  const handleAutoWriteAndRun = (sampleCode: string, sampleStdin: string) => {
    if (!sampleCode || isTypingSample || running(job)) return;
    snapshot();
    setIsTypingSample(true);
    setConsoleCollapsed(false);
    const lines = sampleCode.split("\n");
    let currentLine = 0;
    const stepMs = Math.max(35, Math.min(80, Math.floor(380 / Math.max(1, lines.length))));
    const timer = window.setInterval(() => {
      currentLine += 1;
      const partial = lines.slice(0, currentLine).join("\n");
      update({ code: partial, stdin_input: sampleStdin });
      if (currentLine >= lines.length) {
        window.clearInterval(timer);
        setIsTypingSample(false);
        void execute(false, sampleStdin, sampleCode);
      }
    }, stepMs);
  };

  function menuAction(action: string) {
    const view = editorView.current;
    switch (action) {
      case "open":
        fileInput.current?.click();
        break;
      case "download":
        download();
        break;
      case "save":
        void saveNow();
        break;
      case "reset":
        if (
          window.confirm(
            "Đặt lại về code ban đầu? Bản hiện tại sẽ được giữ trong snapshot trên máy."
          )
        ) {
          snapshot();
          update({ code: ex.topic === "Thử thách sửa lỗi" ? ex.starter_code || "" : "" });
        }
        break;
      case "undo":
        if (view) void undo(view);
        break;
      case "redo":
        if (view) void redo(view);
        break;
      case "select-all":
        if (view) {
          view.dispatch({ selection: { anchor: 0, head: view.state.doc.length } });
          view.focus();
        }
        break;
      case "select-line":
        if (view) {
          const line = view.state.doc.lineAt(view.state.selection.main.head);
          view.dispatch({ selection: { anchor: line.from, head: line.to } });
          view.focus();
        }
        break;
      case "duplicate-line":
        if (view) {
          const line = view.state.doc.lineAt(view.state.selection.main.head);
          const text = `${line.text}${line.number < view.state.doc.lines ? "\n" : ""}`;
          view.dispatch({
            changes: { from: line.to, insert: `\n${text}` },
            selection: { anchor: line.to + 1 + text.length }
          });
          view.focus();
        }
        break;
      case "comment":
        if (view) void toggleComment(view);
        break;
      case "indent":
        if (view) void indentMore(view);
        break;
      case "outdent":
        if (view) void indentLess(view);
        break;
      case "find":
      case "replace":
        if (view) {
          openSearchPanel(view);
          view.focus();
        }
        break;
      case "problem":
      case "code":
        setPanel(action);
        break;
      case "ai":
        setIsChatOpen(true);
        break;
      case "run":
        void execute(false);
        break;
      case "stop":
        if (job)
          void api
            .cancelJob(job.id)
            .then(setJob)
            .catch((e) => setError(describe(e)));
        break;
      case "submit":
        void execute(true);
        break;
      case "format":
        void format();
        break;
      case "shortcuts":
        window.alert(
          "Ctrl+S: Lưu bản nháp\nCtrl+Z / Ctrl+Y: Hoàn tác / Làm lại\nCtrl+Enter: Chạy code\nCtrl+/: Bật/tắt chú thích\nCtrl+F / Ctrl+H: Tìm & thay thế"
        );
        break;
    }
  }

  if (exercise.isError)
    return (
      <div className="p-6" role="alert">
        {describe(exercise.error)} <Button onClick={() => exercise.refetch()}>Thử lại</Button>
      </div>
    );

  if (!exercise.data || !ready)
    return (
      <div className="flex h-full items-center justify-center p-8 text-center text-xs text-muted-foreground">
        {draftError ? (
          <p role="alert">
            {draftError} <Button onClick={() => window.location.reload()}>Thử lại</Button>
          </p>
        ) : (
          <span className="flex items-center gap-2">
            <Loader2 className="h-4 w-4 animate-spin text-primary" />
            Đang tải đề bài, bản nháp và môi trường sandbox…
          </span>
        )}
      </div>
    );

  const ex = exercise.data;
  const isDebuggingChallenge = ex.tags?.includes("debugging");

  const startHorizontalResize = (event: React.PointerEvent<HTMLButtonElement>) => {
    const startX = event.clientX;
    const startLeft = leftWidth;
    const width = event.currentTarget.parentElement?.getBoundingClientRect().width || 1;
    event.currentTarget.setPointerCapture(event.pointerId);
    const move = (moveEvent: PointerEvent) => {
      const delta = ((moveEvent.clientX - startX) / width) * 100;
      const nextLeft = Math.min(55, Math.max(24, startLeft + delta));
      setLeftWidth(nextLeft);
    };
    const stop = () => {
      window.removeEventListener("pointermove", move);
      window.removeEventListener("pointerup", stop);
      window.removeEventListener("pointercancel", stop);
    };
    window.addEventListener("pointermove", move);
    window.addEventListener("pointerup", stop, { once: true });
    window.addEventListener("pointercancel", stop, { once: true });
  };

  const startVerticalResize = (event: React.PointerEvent<HTMLButtonElement>) => {
    const startY = event.clientY;
    const startConsole = consoleHeight;
    const height = centerColRef.current?.getBoundingClientRect().height || 600;
    event.currentTarget.setPointerCapture(event.pointerId);
    if (consoleCollapsed) setConsoleCollapsed(false);
    const move = (moveEvent: PointerEvent) => {
      const delta = ((startY - moveEvent.clientY) / height) * 100;
      const nextHeight = Math.min(68, Math.max(20, startConsole + delta));
      setConsoleHeight(nextHeight);
    };
    const stop = () => {
      window.removeEventListener("pointermove", move);
      window.removeEventListener("pointerup", stop);
      window.removeEventListener("pointercancel", stop);
    };
    window.addEventListener("pointermove", move);
    window.addEventListener("pointerup", stop, { once: true });
    window.addEventListener("pointercancel", stop, { once: true });
  };

  const handleCopyInput = async (text: string, idx: number) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopiedIndex(idx);
      setTimeout(() => setCopiedIndex(null), 1500);
    } catch {}
  };

  const handleCopyCode = async () => {
    try {
      await navigator.clipboard.writeText(draft.code);
      setCopiedCode(true);
      setTimeout(() => setCopiedCode(false), 1500);
    } catch {}
  };

  const examplesList =
    ex.examples && ex.examples.length > 0
      ? ex.examples
      : ex.test_cases
          ?.slice(0, 2)
          .map((t) => ({ input: t.input, output: t.expected_output, explanation: undefined })) ||
        [];

  const lineCount = draft.code ? draft.code.split("\n").length : 1;

  return (
    <div
      className="flex h-full min-w-0 flex-col bg-background select-none sm:select-auto"
      onKeyDown={(event) => {
        if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "s") {
          event.preventDefault();
          void saveNow();
        }
        if (
          (event.ctrlKey || event.metaKey) &&
          event.key === "Enter" &&
          (event.target as HTMLElement).closest(".cm-editor")
        ) {
          event.preventDefault();
          void execute(false);
        }
      }}
    >
      {/* UNIFIED CLOUD IDE TOPBAR (Single Sleek Row) */}
      <div className="flex shrink-0 flex-wrap lg:flex-nowrap items-center justify-between gap-1.5 border-b border-border/80 bg-card px-2.5 py-1.5 shadow-2xs">
        {/* Left: Back + Problem Selector + Prev/Next */}
        <div className="flex items-center gap-1 min-w-0">
          <Link
            to="/exercises"
            className="inline-flex h-7 items-center gap-1 rounded-lg border border-border/70 bg-muted/30 px-2 text-xs font-semibold text-muted-foreground hover:bg-muted hover:text-foreground transition-colors shrink-0"
          >
            <ArrowLeft className="h-3.5 w-3.5" />
            <span className="hidden sm:inline">Kho bài</span>
          </Link>

          {/* Prev / Next Quick Switcher */}
          <div className="hidden md:flex items-center rounded-lg border border-border/70 bg-muted/20 p-0.5 shrink-0">
            <Button
              asChild={!!prevEx}
              disabled={!prevEx}
              variant="ghost"
              size="icon"
              className="h-6 w-6 rounded-md"
              title={prevEx ? `Bài trước: ${prevEx.title}` : "Đây là bài đầu tiên"}
            >
              {prevEx ? (
                <Link to={`/lab?exercise=${prevEx.id}`}>
                  <ChevronLeft className="h-3.5 w-3.5" />
                </Link>
              ) : (
                <span>
                  <ChevronLeft className="h-3.5 w-3.5 opacity-40" />
                </span>
              )}
            </Button>

            {allExercises.length > 0 && (
              <select
                aria-label="Chọn nhanh bài tập"
                value={id}
                onChange={(e) => navigate(`/lab?exercise=${e.target.value}`)}
                className="max-w-[165px] xl:max-w-[195px] truncate bg-transparent px-1 text-xs font-bold text-foreground outline-none cursor-pointer"
              >
                {allExercises.map((item, idx) => (
                  <option key={item.id} value={item.id} className="bg-card text-foreground">
                    #{String(idx + 1).padStart(2, "0")} · {item.title} ({item.difficulty})
                  </option>
                ))}
              </select>
            )}

            <Button
              asChild={!!nextEx}
              disabled={!nextEx}
              variant="ghost"
              size="icon"
              className="h-6 w-6 rounded-md"
              title={nextEx ? `Bài tiếp theo: ${nextEx.title}` : "Đây là bài cuối cùng"}
            >
              {nextEx ? (
                <Link to={`/lab?exercise=${nextEx.id}`}>
                  <ChevronRight className="h-3.5 w-3.5" />
                </Link>
              ) : (
                <span>
                  <ChevronRight className="h-3.5 w-3.5 opacity-40" />
                </span>
              )}
            </Button>
          </div>

          {/* Mobile / Accessible Title */}
          <h1 className="md:sr-only text-xs font-bold text-foreground truncate max-w-[180px]">
            {ex.title}
          </h1>

          {/* Compact IDE Menus right in Topbar on XL */}
          <div className="hidden xl:block ml-1">
            <EditorMenus menus={menus} onAction={menuAction} compact />
          </div>
        </div>

        {/* Center: Primary IDE Execution Controls (LeetCode Style) */}
        <div className="flex items-center gap-1.5 rounded-xl border border-border/80 bg-muted/30 p-1 shadow-2xs">
          <Button
            size="sm"
            variant="secondary"
            className="rounded-lg h-7 px-3 text-xs font-bold bg-card hover:bg-primary/10 hover:text-primary border border-border/60 shadow-2xs transition-all"
            disabled={busy || running(job)}
            onClick={() => execute(false)}
          >
            <Play className="mr-1.5 h-3.5 w-3.5 fill-current text-emerald-500" />
            Chạy
          </Button>

          <Button
            size="sm"
            variant="ghost"
            className="rounded-lg h-7 px-2.5 text-xs font-semibold text-muted-foreground hover:text-destructive"
            disabled={!running(job) || job?.status === "cancelling"}
            onClick={() => {
              if (job)
                void api
                  .cancelJob(job.id)
                  .then(setJob)
                  .catch((e) => setError(describe(e)));
            }}
          >
            <Square className="mr-1 h-3 w-3 fill-current text-destructive" />
            Dừng
          </Button>

          <Button
            size="sm"
            className="rounded-lg h-7 px-3.5 text-xs font-bold bg-gradient-primary text-white shadow-xs hover:opacity-95 transition-all"
            disabled={busy || running(job)}
            onClick={() => execute(true)}
          >
            <Send className="mr-1.5 h-3 w-3" />
            Nộp chấm điểm
          </Button>
        </div>

        {/* Right: Save Draft + Viva AI Tutor Toggle */}
        <div className="flex items-center gap-1.5 shrink-0">
          <Button
            size="sm"
            variant="ghost"
            className="hidden sm:inline-flex rounded-lg h-8 px-2.5 text-xs font-medium text-muted-foreground hover:text-foreground"
            onClick={saveNow}
            title="Lưu bản nháp (Ctrl+S)"
          >
            <Save className="mr-1.5 h-3.5 w-3.5 text-primary" />
            Lưu bản nháp
          </Button>

          <Button
            size="sm"
            variant={isChatOpen ? "default" : "outline"}
            className={`rounded-xl h-8 px-3 text-xs font-bold gap-1.5 transition-all ${
              isChatOpen
                ? "bg-primary text-primary-foreground shadow-xs"
                : "border-primary/35 bg-primary/5 text-primary hover:bg-primary/15"
            }`}
            onClick={() => setIsChatOpen(!isChatOpen)}
            aria-expanded={isChatOpen}
            aria-label="Trợ lý AI trên thanh công cụ"
          >
            <Sparkles className="h-3.5 w-3.5" />
            <span>Trợ lý AI</span>
            <span
              className={`h-1.5 w-1.5 rounded-full ${
                isChatOpen ? "bg-emerald-300 animate-pulse" : "bg-emerald-500"
              }`}
            />
          </Button>
        </div>
      </div>

      {/* Sub-menubar only on screens smaller than XL */}
      <div className="xl:hidden border-b border-border/70">
        <EditorMenus menus={menus} onAction={menuAction} />
      </div>

      {(error || draftError) && (
        <div
          role="alert"
          className="shrink-0 flex items-center justify-between border-b border-destructive/20 bg-destructive/8 px-4 py-1.5 text-xs font-medium text-destructive"
        >
          <span>{error || draftError}</span>
          <button
            type="button"
            onClick={() => setError("")}
            className="text-[11px] underline hover:opacity-80"
          >
            Đóng
          </button>
        </div>
      )}

      {/* Mobile Navigation Tabs (< lg) */}
      <nav
        aria-label="Các phần thực hành"
        className="flex shrink-0 gap-1.5 border-b border-border/80 p-1.5 lg:hidden bg-muted/30"
      >
        {[
          { id: "problem", title: "Đề bài" },
          { id: "code", title: "Code và kết quả" }
        ].map((item) => (
          <Button
            key={item.id}
            size="sm"
            variant={panel === item.id ? "secondary" : "ghost"}
            onClick={() => setPanel(item.id)}
            aria-pressed={panel === item.id}
            className="flex-1 h-8 text-xs font-semibold"
          >
            {item.title}
          </Button>
        ))}
        <Button
          size="sm"
          variant={isChatOpen ? "default" : "outline"}
          onClick={() => setIsChatOpen(!isChatOpen)}
          aria-pressed={isChatOpen}
          className="flex-1 h-8 text-xs font-bold gap-1"
        >
          <Sparkles className="h-3.5 w-3.5" /> Trợ lý AI
        </Button>
      </nav>

      {/* MAIN IDE WORKSPACE (2 OR 3 COLUMNS ON DESKTOP) */}
      <div
        className={`grid min-h-0 flex-1 grid-cols-1 ${
          isChatOpen && dockedChat
            ? "lg:grid-cols-[var(--lab-left)_6px_1fr_360px] xl:grid-cols-[var(--lab-left)_6px_1fr_390px]"
            : "lg:grid-cols-[var(--lab-left)_6px_1fr]"
        }`}
        style={
          {
            "--lab-left": `${leftWidth}%`
          } as React.CSSProperties
        }
      >
        {/* COLUMN 1: PROBLEM STATEMENT PANEL */}
        <section
          className={`${
            panel === "problem" ? "flex" : "hidden"
          } min-h-0 flex-col overflow-y-auto p-4 sm:p-5 lg:col-start-1 lg:flex bg-card/70 space-y-4`}
        >
          {/* Problem Metadata Header Card */}
          <div className="rounded-2xl border border-border/80 bg-card p-4 shadow-2xs space-y-2.5">
            <div className="flex flex-wrap items-center gap-2">
              {currentIndex >= 0 && (
                <span className="rounded-md bg-muted px-2 py-0.5 font-mono text-[11px] font-bold text-muted-foreground">
                  #{String(currentIndex + 1).padStart(2, "0")}
                </span>
              )}
              <span
                className={`inline-flex items-center rounded-md px-2.5 py-0.5 text-[11px] font-bold ${
                  ex.difficulty === "Dễ"
                    ? "border border-emerald-500/30 bg-emerald-500/10 text-emerald-600 dark:text-emerald-400"
                    : ex.difficulty === "Khó"
                    ? "border border-rose-500/30 bg-rose-500/10 text-rose-600 dark:text-rose-400"
                    : "border border-amber-500/30 bg-amber-500/10 text-amber-600 dark:text-amber-400"
                }`}
              >
                {ex.difficulty}
              </span>
              {isDebuggingChallenge && (
                <span className="inline-flex items-center gap-1 rounded-md border border-amber-500/40 bg-amber-500/15 px-2 py-0.5 text-[10px] font-bold text-amber-600 dark:text-amber-400">
                  <Bug size={11} /> Thử thách sửa lỗi
                </span>
              )}
              <span className="rounded-md bg-primary/10 px-2 py-0.5 text-[11px] font-semibold text-primary">
                {ex.topic}
              </span>
              {ex.best_score === 100 && (
                <span className="ml-auto inline-flex items-center gap-1 rounded-full bg-emerald-500/15 px-2.5 py-0.5 text-[10px] font-bold text-emerald-600 dark:text-emerald-400">
                  <CheckCircle2 size={12} /> Đã đạt 100đ
                </span>
              )}
            </div>

            <h2 className="text-base sm:text-lg font-extrabold text-foreground leading-snug">
              {ex.title}
            </h2>

            <div className="flex flex-wrap items-center gap-3 pt-1 text-[11px] text-muted-foreground font-mono">
              <span className="flex items-center gap-1">
                <Clock className="h-3.5 w-3.5 text-primary" /> Giới hạn: {ex.time_limit || 3}s
              </span>
              <span>·</span>
              <span>Bộ nhớ: 128 MB</span>
              <span>·</span>
              <span>{ex.test_count || 8} bộ test tự động</span>
            </div>
          </div>

          {/* Mô tả bài toán */}
          <div className="space-y-2 rounded-2xl border border-border/70 bg-card p-4 shadow-2xs">
            <h3 className="text-xs font-extrabold uppercase tracking-wider text-foreground flex items-center gap-2">
              <FileText className="h-4 w-4 text-primary" /> Mô tả bài toán
            </h3>
            <p className="whitespace-pre-wrap text-xs sm:text-[13px] leading-relaxed text-foreground/90 font-sans">
              {ex.description}
            </p>
          </div>

          {/* Đầu vào & Đầu ra */}
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-1 xl:grid-cols-2">
            {ex.input_format && (
              <div className="space-y-1.5 rounded-xl border border-border/80 bg-muted/25 p-3.5">
                <h3 className="text-xs font-bold text-primary flex items-center gap-1.5">
                  <ArrowDownLeft className="h-4 w-4 text-primary" /> Đầu vào (Input)
                </h3>
                <p className="whitespace-pre-wrap text-xs text-muted-foreground leading-relaxed">
                  {ex.input_format}
                </p>
              </div>
            )}

            {ex.output_format && (
              <div className="space-y-1.5 rounded-xl border border-border/80 bg-muted/25 p-3.5">
                <h3 className="text-xs font-bold text-primary flex items-center gap-1.5">
                  <ArrowUpRight className="h-4 w-4 text-primary" /> Đầu ra (Output)
                </h3>
                <p className="whitespace-pre-wrap text-xs text-muted-foreground leading-relaxed">
                  {ex.output_format}
                </p>
              </div>
            )}
          </div>

          {/* Giới hạn & Ràng buộc */}
          {ex.constraints && (
            <div className="space-y-1.5 rounded-xl border border-amber-500/25 bg-amber-500/5 p-3.5">
              <h3 className="text-xs font-bold text-amber-600 dark:text-amber-400 flex items-center gap-2">
                <ShieldAlert className="h-4 w-4" /> Giới hạn & Ràng buộc
              </h3>
              <div className="text-xs text-muted-foreground space-y-1">
                {Array.isArray(ex.constraints) ? (
                  <ul className="list-disc pl-4 space-y-1">
                    {ex.constraints.map((c, idx) => (
                      <li key={idx}>{c}</li>
                    ))}
                  </ul>
                ) : (
                  <p className="whitespace-pre-wrap">{ex.constraints}</p>
                )}
              </div>
            </div>
          )}

          {/* Ví dụ minh họa & Giải thích */}
          <div className="space-y-3 pt-1">
            <h3 className="text-xs font-extrabold uppercase tracking-wider text-foreground flex items-center gap-2">
              <BookOpen className="h-4 w-4 text-primary" /> Ví dụ minh họa & Giải thích
            </h3>

            {examplesList.map((example, i) => (
              <div
                key={i}
                className="rounded-2xl border border-border/80 bg-card p-3.5 text-xs space-y-2.5 shadow-2xs"
              >
                <div className="flex flex-wrap items-center justify-between gap-2 border-b border-border/70 pb-2">
                  <span className="font-bold text-xs text-foreground">
                    Ví dụ {i + 1} — Input & Output
                  </span>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => handleCopyInput(example.input, i)}
                      className="inline-flex items-center gap-1 rounded-md border border-border/70 bg-muted/40 px-2 py-0.5 text-[11px] font-medium text-muted-foreground hover:text-foreground transition-colors"
                    >
                      {copiedIndex === i ? (
                        <Check size={11} className="text-emerald-500" />
                      ) : (
                        <Copy size={11} />
                      )}
                      <span>{copiedIndex === i ? "Đã chép" : "Sao chép input"}</span>
                    </button>

                    <button
                      type="button"
                      disabled={busy || running(job)}
                      onClick={() => void execute(false, example.input)}
                      className="inline-flex items-center gap-1 rounded-md border border-primary/30 bg-primary/10 px-2 py-0.5 text-[11px] font-bold text-primary hover:bg-primary/20 transition-colors"
                    >
                      <Zap size={11} /> Chạy ví dụ {i + 1}
                    </button>
                  </div>
                </div>

                <div className="grid gap-2 sm:grid-cols-2">
                  <div className="space-y-1">
                    <p className="text-[10px] font-bold text-muted-foreground uppercase">
                      Đầu vào (Input):
                    </p>
                    <pre className="rounded-lg bg-code-bg p-2.5 font-mono text-[11px] whitespace-pre-wrap break-words border border-border/60">
                      {example.input || "(trống)"}
                    </pre>
                  </div>

                  <div className="space-y-1">
                    <p className="text-[10px] font-bold text-muted-foreground uppercase">
                      Đầu ra (Output):
                    </p>
                    <pre className="rounded-lg bg-code-bg p-2.5 font-mono text-[11px] whitespace-pre-wrap break-words border border-border/60">
                      {example.output}
                    </pre>
                  </div>
                </div>

                {example.explanation && (
                  <div className="rounded-xl border border-primary/20 bg-primary/5 p-2.5 text-[11px] leading-relaxed text-muted-foreground">
                    <span className="font-bold text-primary flex items-center gap-1 mb-0.5">
                      <Lightbulb className="h-3.5 w-3.5" /> Giải thích:
                    </span>
                    {example.explanation}
                  </div>
                )}
              </div>
            ))}
          </div>

          {/* Socratic Hint Helper Callout */}
          <div className="rounded-2xl border border-primary/25 bg-gradient-hero p-3.5 flex items-center justify-between gap-3">
            <div className="space-y-0.5">
              <p className="text-xs font-bold text-foreground flex items-center gap-1.5">
                <Sparkles className="h-3.5 w-3.5 text-primary" /> Cần gợi mở hướng giải?
              </p>
              <p className="text-[11px] text-muted-foreground">
                Nhận gợi ý Socratic 3 mức độ mà không lộ code lời giải.
              </p>
            </div>
            <Button
              size="sm"
              variant="outline"
              className="shrink-0 rounded-xl h-8 text-xs font-bold border-primary/30 text-primary bg-card/80 hover:bg-primary/10"
              onClick={() => ask("hint")}
            >
              Gợi ý ngay
            </Button>
          </div>
        </section>

        {/* COLUMN RESIZER (Problem <-> Editor) */}
        <button
          type="button"
          className="group hidden cursor-col-resize touch-none items-center justify-center bg-border/50 hover:bg-primary/60 focus-visible:outline-none lg:flex transition-colors"
          style={{ gridColumn: 2 }}
          aria-label="Điều chỉnh chiều rộng khung đề"
          onPointerDown={startHorizontalResize}
        >
          <GripVertical className="h-4 w-4 text-muted-foreground/50 group-hover:text-white" />
        </button>

        {/* COLUMN 2: FULL-HEIGHT CODE EDITOR + VERTICALLY RESIZABLE CONSOLE */}
        <section
          ref={centerColRef}
          className={`${
            panel === "code" ? "flex" : "hidden"
          } min-h-0 flex-col overflow-hidden lg:col-start-3 lg:flex bg-card`}
        >
          {/* VS Code Style File Tab Bar + 3-Level Hint Quick Bar + Editor Tools */}
          <div className="flex h-9 shrink-0 items-center justify-between gap-2 overflow-x-auto border-b border-border/80 bg-muted/35 px-2.5">
            <div className="flex items-center gap-2 shrink-0">
              <div className="flex items-center gap-1.5 rounded-t-lg border-t-2 border-primary bg-card px-2.5 py-1 text-xs font-semibold text-foreground shadow-2xs">
                <FileCode className="h-3.5 w-3.5 text-primary shrink-0" />
                <input
                  aria-label="Tên tệp Python"
                  className="w-16 sm:w-20 bg-transparent outline-none font-mono text-xs font-semibold"
                  value={draft.filename}
                  maxLength={80}
                  onChange={(e) => update({ filename: e.target.value })}
                />
              </div>

              {/* 3-Level Hint Quick Selector in Code / Terminal Area */}
              <div
                className="flex items-center gap-1 rounded-lg border border-amber-500/30 bg-amber-500/10 px-1.5 py-0.5"
                role="group"
                aria-label="Gợi ý 3 cấp độ tại Terminal"
              >
                <button
                  type="button"
                  onClick={() => setShowHintLevels((v) => !v)}
                  aria-expanded={showHintLevels}
                  title="Bấm để hiện các cấp gợi ý"
                  className="flex items-center gap-1 rounded px-1.5 py-0.5 text-[10px] font-bold text-amber-600 hover:bg-amber-500/20 dark:text-amber-400"
                >
                  <Lightbulb className="h-3 w-3" />
                  <span>Gợi ý {showHintLevels ? "▴" : "▾"}</span>
                </button>
                {showHintLevels && (<>
                <button
                  type="button"
                  onClick={() => openHintInTerminal(1)}
                  title="Gợi ý Cấp 1: Định hướng tư duy & Hiểu bài toán"
                  className={`rounded px-1.5 py-0.5 text-[10px] font-bold transition-colors ${
                    tab === "hints" && hintLevel === 1
                      ? "bg-amber-500 text-white shadow-2xs"
                      : "text-amber-700 dark:text-amber-300 hover:bg-amber-500/20"
                  }`}
                >
                  Cấp 1
                </button>
                <button
                  type="button"
                  onClick={() => openHintInTerminal(2)}
                  title="Gợi ý Cấp 2: Phân tích thuật toán chi tiết & Trường hợp biên"
                  className={`rounded px-1.5 py-0.5 text-[10px] font-bold transition-colors ${
                    tab === "hints" && hintLevel === 2
                      ? "bg-cyan-600 text-white shadow-2xs"
                      : "text-amber-700 dark:text-amber-300 hover:bg-amber-500/20"
                  }`}
                >
                  Cấp 2
                </button>
                <button
                  type="button"
                  onClick={() => openHintInTerminal(3)}
                  title="Gợi ý Cấp 3: AI tự động viết Code mẫu & Chạy thử"
                  className={`inline-flex items-center gap-1 rounded px-1.5 py-0.5 text-[10px] font-bold transition-colors ${
                    tab === "hints" && hintLevel === 3
                      ? "bg-primary text-white shadow-2xs"
                      : "bg-primary/15 text-primary hover:bg-primary/25"
                  }`}
                >
                  <Zap className="h-2.5 w-2.5" />
                  <span>Cấp 3 (Code mẫu)</span>
                </button>
                </>)}
              </div>
            </div>

            {/* Compact Editor Toolbar Icons */}
            <div className="flex items-center gap-0.5">
              <Button
                size="sm"
                variant="ghost"
                className="h-7 px-2 text-[11px] font-medium text-muted-foreground hover:text-foreground"
                disabled={busy}
                onClick={format}
                title="Định dạng code chuẩn PEP8 bằng Ruff"
              >
                <Wand2 className="mr-1 h-3 w-3 text-primary" /> Format
              </Button>

              <Button
                size="sm"
                variant="ghost"
                className="h-7 px-2 text-[11px] font-medium text-muted-foreground hover:text-foreground"
                onClick={handleCopyCode}
                title="Sao chép mã nguồn"
              >
                {copiedCode ? (
                  <Check className="mr-1 h-3 w-3 text-emerald-500" />
                ) : (
                  <Copy className="mr-1 h-3 w-3" />
                )}
                <span className="hidden sm:inline">{copiedCode ? "Đã chép" : "Chép"}</span>
              </Button>

              <Button
                size="sm"
                variant="ghost"
                className="h-7 px-2 text-[11px] font-medium text-muted-foreground hover:text-foreground"
                onClick={() => fileInput.current?.click()}
                title="Mở tệp .py từ máy tính"
              >
                <FolderOpen className="mr-1 h-3 w-3" />
                <span className="hidden sm:inline">Mở .py</span>
              </Button>

              <Button
                size="sm"
                variant="ghost"
                className="h-7 px-2 text-[11px] font-medium text-muted-foreground hover:text-foreground"
                onClick={download}
                title="Tải tệp .py về máy"
              >
                <Download className="mr-1 h-3 w-3" />
                <span className="hidden sm:inline">Tải về</span>
              </Button>

              <Button
                size="sm"
                variant="ghost"
                className="h-7 px-2 text-[11px] font-medium text-muted-foreground hover:text-destructive"
                onClick={() => {
                  if (
                    window.confirm(
                      "Đặt lại về code ban đầu? Bản nháp hiện tại sẽ được lưu trong lịch sử."
                    )
                  ) {
                    snapshot();
                    update({ code: ex.topic === "Thử thách sửa lỗi" ? ex.starter_code || "" : "" });
                  }
                }}
                title="Đặt lại code mẫu ban đầu"
              >
                <RotateCcw className="mr-1 h-3 w-3" />
                <span className="hidden sm:inline">Đặt lại</span>
              </Button>

              <input
                ref={fileInput}
                type="file"
                accept=".py"
                className="hidden"
                onChange={async (event) => {
                  const file = event.target.files?.[0];
                  event.target.value = "";
                  if (!file) return;
                  const before = latest.current;
                  try {
                    if (!file.name.endsWith(".py") || file.size > 65536) {
                      throw new Error("Chọn tệp .py UTF-8 tối đa 64 KB.");
                    }
                    const code = new TextDecoder("utf-8", { fatal: true }).decode(
                      await file.arrayBuffer()
                    );
                    if (!mounted.current) return;
                    if (latest.current !== before)
                      throw new Error("Code đã thay đổi trong lúc đọc tệp. Hãy mở lại.");
                    if (!window.confirm("Thay code hiện tại bằng tệp đã chọn?")) return;
                    snapshot();
                    update({ code, filename: file.name });
                  } catch (e) {
                    setError(describe(e));
                  }
                }}
              />
            </div>
          </div>

          {/* FULL-HEIGHT FLEXIBLE CODEMIRROR 6 EDITOR */}
          <div className="ide-codemirror-wrapper">
            <CodeMirror
              value={draft.code}
              height="100%"
              className="h-full w-full"
              theme={resolvedTheme === "dark" ? oneDark : "light"}
              extensions={editorExtensions}
              onChange={(code) => update({ code })}
              onCreateEditor={(view) => {
                editorView.current = view;
              }}
              aria-label="Mã nguồn Python"
            />
          </div>

          {/* VERTICAL SPLITTER HANDLE (Editor <-> Console) */}
          <button
            type="button"
            onPointerDown={startVerticalResize}
            aria-label="Điều chỉnh chiều cao khung kết quả"
            className="group flex h-2 shrink-0 cursor-row-resize touch-none items-center justify-center border-t border-border/80 bg-muted/40 hover:bg-primary/40 transition-colors"
          >
            <GripHorizontal className="h-3 w-3 text-muted-foreground/50 group-hover:text-primary" />
          </button>

          {/* CONSOLE & TESTBENCH PANEL (Resizable Height) */}
          <div
            className="shrink-0 overflow-hidden transition-[height] duration-75"
            style={{
              height: consoleCollapsed ? "40px" : `${consoleHeight}%`
            }}
          >
            <LabResults
              tab={tab}
              onTab={setTab}
              stdin={draft.stdin_input}
              onStdin={(stdin_input) => update({ stdin_input })}
              job={job}
              submissions={history.data || []}
              historyLoading={history.isPending}
              stale={!!job && jobCode !== draft.code}
              example={ex.test_cases?.[0]}
              examples={examplesList}
              nextExercise={nextEx ? { id: nextEx.id, title: nextEx.title } : undefined}
              onAsk={() => ask("debug")}
              onRunQuick={() => void execute(false)}
              collapsed={consoleCollapsed}
              onToggleCollapse={() => setConsoleCollapsed((c) => !c)}
              hintLevel={hintLevel}
              onHintLevel={openHintInTerminal}
              hintGuide={hintGuideQuery.data || null}
              onAutoWriteAndRun={handleAutoWriteAndRun}
              onInsertSampleCode={handleInsertSampleCode}
              isTypingSample={isTypingSample}
              onViewSubmission={(submissionId) => {
                if (running(job)) {
                  setError("Hãy chờ hoặc dừng lần chạy trước khi xem lại bài nộp cũ.");
                  return;
                }
                void api
                  .fetchSubmission(submissionId)
                  .then((result) => {
                    setJob(result);
                    setJobCode(result.code ?? "");
                    setConsoleCollapsed(false);
                    setTab("results");
                  })
                  .catch((e) => setError(describe(e)));
              }}
            />
          </div>

          {history.isError && (
            <p role="alert" className="px-3 py-1.5 text-xs text-destructive border-t">
              {describe(history.error)}{" "}
              <Button
                size="sm"
                variant="outline"
                className="h-6 text-xs"
                onClick={() => history.refetch()}
              >
                Tải lại lịch sử
              </Button>
            </p>
          )}

          {/* VS CODE STYLE BOTTOM STATUS BAR */}
          <div className="flex h-6 shrink-0 items-center justify-between border-t border-border/80 bg-muted/40 px-3 font-mono text-[10px] text-muted-foreground">
            <div className="flex items-center gap-3">
              <p role="status" className="font-sans font-semibold text-foreground/85">
                {status}
              </p>
              <span className="hidden sm:inline">·</span>
              <span className="hidden sm:inline">{lineCount} dòng</span>
              <span className="hidden md:inline">·</span>
              <span className="hidden md:inline">UTF-8 · 4 Spaces</span>
            </div>
            <div className="flex items-center gap-3">
              <span className="hidden sm:inline">Ctrl+Enter: Chạy · Ctrl+S: Lưu</span>
              <span className="text-primary font-semibold">AutoRunner Sandbox</span>
            </div>
          </div>
        </section>

        {/* COLUMN 3: DOCKED VIVA AI TUTOR PANEL (When Docked on Desktop) */}
        {isChatOpen && dockedChat && isDesktop && (
          <div
            className="flex lg:col-start-4 min-h-0 flex-col border-l border-border/80 bg-card overflow-hidden"
            role="dialog"
            aria-label="Khung trò chuyện Trợ lý AI"
          >
            <ChatPanel
              exerciseId={id}
              exerciseTitle={ex.title}
              code={draft.code}
              job={job}
              request={request}
              docked={true}
              onToggleDock={() => setDockedChat(false)}
              onClose={() => setIsChatOpen(false)}
            />
          </div>
        )}
      </div>

      {/* FLOATING POPUP & BUBBLE (Mobile OR Undocked Mode OR Closed Trigger) */}
      <div className="fixed bottom-5 right-5 z-50 flex flex-col items-end gap-3 pointer-events-none">
        {isChatOpen && (!dockedChat || !isDesktop) && (
          <div
            className="pointer-events-auto w-[420px] max-w-[calc(100vw-2rem)] h-[580px] max-h-[calc(100vh-6rem)] rounded-2xl border border-border/80 bg-card shadow-2xl flex flex-col overflow-hidden animate-in fade-in zoom-in-95 duration-200 ring-1 ring-black/10"
            role="dialog"
            aria-label="Khung trò chuyện Trợ lý AI"
          >
            <ChatPanel
              exerciseId={id}
              exerciseTitle={ex.title}
              code={draft.code}
              job={job}
              request={request}
              docked={false}
              onToggleDock={() => setDockedChat(true)}
              onClose={() => setIsChatOpen(false)}
            />
          </div>
        )}

        {/* Floating Chat Bubble Trigger (Always accessible for quick click & E2E tests) */}
        {!isChatOpen && (
          <button
            type="button"
            onClick={() => setIsChatOpen(true)}
            aria-label="Trợ lý Viva AI"
            aria-expanded={isChatOpen}
            className="pointer-events-auto group relative flex h-12 w-12 items-center justify-center rounded-full bg-gradient-primary text-white shadow-large transition-all duration-300 hover:scale-105 active:scale-95 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary"
          >
            <span className="absolute -inset-1 rounded-full bg-primary/25 animate-ping opacity-75" />
            <Sparkles className="h-5 w-5 transition-transform group-hover:scale-110" />
            <span className="absolute -top-0.5 -right-0.5 flex h-4 w-4 items-center justify-center rounded-full bg-emerald-500 text-[9px] font-bold text-white border-2 border-background">
              AI
            </span>
            <span className="pointer-events-none absolute right-14 whitespace-nowrap rounded-xl bg-foreground/95 px-3 py-1.5 text-xs font-semibold text-background shadow-lg opacity-0 group-hover:opacity-100 transition-opacity">
              Mở Gia sư Viva AI
            </span>
          </button>
        )}
      </div>
    </div>
  );
}
