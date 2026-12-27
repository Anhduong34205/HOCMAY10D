import {
  AlertCircle,
  Check,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  ChevronUp,
  Clock3,
  FileClock,
  Loader2,
  Terminal,
  XCircle,
  Copy,
  Play,
  ArrowDownLeft,
  ShieldCheck,
  Sparkles,
  Award,
  Eraser,
  Lightbulb,
  Compass,
  Wand2
} from "lucide-react";
import { useState } from "react";
import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import type { ExecutionJob, ExerciseHintGuide, Submission } from "@/services/apiService";
import VivaPanel from "./VivaPanel";

export type OutputTab = "input" | "output" | "errors" | "results" | "hints" | "history";

const labels: Record<string, string> = {
  queued: "Đang chờ",
  running: "Đang chạy",
  cancelling: "Đang dừng",
  completed: "Đã hoàn tất",
  cancelled: "Đã dừng",
  system_error: "Chưa thực hiện được",
  Accepted: "Đạt",
  Success: "Chạy thành công",
  "Wrong Answer": "Chưa đúng",
  "Runtime Error": "Lỗi khi chạy",
  "Time Limit Exceeded": "Quá thời gian",
  "Output Limit Exceeded": "Quá giới hạn đầu ra",
  "Syntax Error": "Lỗi cú pháp",
  "Memory Limit Exceeded": "Quá bộ nhớ"
};

export const verdictLabel = (value?: string) => (value ? labels[value] || value : "Chưa chấm");
const busy = (job: ExecutionJob | null) => !!job && ["queued", "running", "cancelling"].includes(job.status);

export function LabResults({
  tab,
  onTab,
  stdin,
  onStdin,
  job,
  submissions,
  historyLoading,
  onViewSubmission,
  onAsk,
  stale,
  example,
  examples,
  nextExercise,
  onRunQuick,
  collapsed,
  onToggleCollapse,
  hintLevel = 1,
  onHintLevel,
  hintGuide,
  onAutoWriteAndRun,
  onInsertSampleCode,
  isTypingSample
}: {
  tab: OutputTab;
  onTab: (tab: OutputTab) => void;
  stdin: string;
  onStdin: (text: string) => void;
  job: ExecutionJob | null;
  submissions: Submission[];
  historyLoading: boolean;
  onViewSubmission: (id: string) => void;
  onAsk: () => void;
  stale: boolean;
  example?: { input: string; expected_output: string };
  examples?: Array<{ input: string; output: string; explanation?: string }>;
  nextExercise?: { id: string; title: string };
  onRunQuick?: () => void;
  collapsed?: boolean;
  onToggleCollapse?: () => void;
  hintLevel?: 1 | 2 | 3;
  onHintLevel?: (lvl: 1 | 2 | 3) => void;
  hintGuide?: ExerciseHintGuide | null;
  onAutoWriteAndRun?: (sampleCode: string, sampleStdin: string) => void;
  onInsertSampleCode?: (sampleCode: string) => void;
  isTypingSample?: boolean;
}) {
  const [copied, setCopied] = useState(false);

  const copyOutput = async (text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch {}
  };

  const tabs = [
    { id: "input", label: "Dữ liệu vào", icon: ArrowDownLeft },
    { id: "output", label: "Output", icon: Terminal },
    { id: "errors", label: "Lỗi", icon: AlertCircle },
    { id: "results", label: "Chấm bài", icon: CheckCircle2 },
    { id: "hints", label: "Gợi ý 3 cấp", icon: Lightbulb },
    { id: "history", label: "Lịch sử", icon: FileClock }
  ] as const;

  const sampleList = examples && examples.length > 0
    ? examples
    : example
    ? [{ input: example.input, output: example.expected_output }]
    : [];

  return (
    <section
      className="flex h-full min-h-0 flex-col bg-card"
      aria-label="Kết quả thực hành"
    >
      {/* Console Tabs Header */}
      <div
        className="flex h-10 shrink-0 items-center gap-1 overflow-x-auto border-b border-border/80 bg-muted/35 px-2.5"
        role="tablist"
        aria-label="Kết quả và dữ liệu vào"
      >
        <div className="mr-1.5 hidden items-center gap-1.5 border-r border-border/70 pr-2.5 text-[11px] font-bold uppercase tracking-wider text-muted-foreground sm:flex">
          <Terminal className="h-3.5 w-3.5 text-primary" />
          <span>Console</span>
        </div>

        {tabs.map((item) => {
          const Icon = item.icon;
          const isActive = tab === item.id;
          const hasErr = item.id === "errors" && !!(job?.stderr || job?.error);
          return (
            <button
              key={item.id}
              role="tab"
              aria-selected={isActive}
              onClick={() => {
                onTab(item.id);
                if (collapsed && onToggleCollapse) onToggleCollapse();
              }}
              className={`relative flex h-7 items-center gap-1.5 rounded-lg px-2.5 text-xs font-semibold transition-all ${
                isActive
                  ? "bg-card text-primary shadow-xs ring-1 ring-border/80"
                  : "text-muted-foreground hover:bg-card/60 hover:text-foreground"
              }`}
            >
              <Icon className={`h-3.5 w-3.5 ${hasErr ? "text-destructive" : ""}`} />
              <span>{item.label}</span>
              {hasErr && (
                <span className="h-2 w-2 rounded-full bg-destructive animate-pulse" />
              )}
              {item.id === "results" && job?.score != null && (
                <span
                  className={`rounded px-1.5 py-0.2 font-mono text-[10px] font-bold ${
                    job.score === 100
                      ? "bg-emerald-500/15 text-emerald-600 dark:text-emerald-400"
                      : "bg-amber-500/15 text-amber-600 dark:text-amber-400"
                  }`}
                >
                  {job.score}đ
                </span>
              )}
              {item.id === "hints" && (
                <span className="rounded bg-amber-500/15 px-1.5 py-0.2 font-mono text-[10px] font-bold text-amber-600 dark:text-amber-400">
                  Cấp {hintLevel}/3
                </span>
              )}
              {item.id === "history" && submissions.length > 0 && (
                <span className="rounded bg-muted px-1.5 py-0.2 font-mono text-[10px] text-muted-foreground font-bold">
                  {submissions.length}
                </span>
              )}
            </button>
          );
        })}

        {/* Right Side Status & Collapse Toggle */}
        <div className="ml-auto flex shrink-0 items-center gap-2 pl-2">
          {job && (
            <div className="flex items-center gap-1.5 text-[11px] font-medium">
              {busy(job) && <Loader2 size={12} className="animate-spin text-primary" />}
              <span
                className={`inline-flex items-center rounded-md px-2 py-0.5 font-bold text-[10px] ${
                  job.verdict === "Accepted" || job.score === 100
                    ? "bg-emerald-500/15 text-emerald-600 dark:text-emerald-400 border border-emerald-500/25"
                    : job.verdict === "Success"
                    ? "bg-primary/10 text-primary border border-primary/20"
                    : job.stderr || job.error
                    ? "bg-destructive/10 text-destructive border border-destructive/20"
                    : "bg-muted text-muted-foreground"
                }`}
              >
                {verdictLabel(job.verdict || job.status)}
              </span>
              {(job.duration_ms ?? job.elapsed_ms) != null && (
                <span className="hidden sm:inline-flex items-center gap-1 font-mono text-[10px] text-muted-foreground bg-background/80 border border-border/60 px-1.5 py-0.5 rounded">
                  <Clock3 size={10} /> {job.duration_ms ?? job.elapsed_ms}ms
                </span>
              )}
            </div>
          )}

          {onToggleCollapse && (
            <button
              type="button"
              onClick={onToggleCollapse}
              title={collapsed ? "Mở rộng khung Console" : "Thu gọn khung Console"}
              aria-label={collapsed ? "Mở rộng khung Console" : "Thu gọn khung Console"}
              className="flex h-6 w-6 items-center justify-center rounded-md text-muted-foreground hover:bg-muted hover:text-foreground transition-colors"
            >
              {collapsed ? <ChevronUp size={14} /> : <ChevronDown size={14} />}
            </button>
          )}
        </div>
      </div>

      {!collapsed && stale && tab !== "input" && tab !== "history" && tab !== "hints" && (
        <div className="shrink-0 bg-amber-500/10 px-3.5 py-1.5 text-[11px] font-medium text-amber-700 dark:text-amber-300 border-b border-amber-500/20 flex items-center justify-between">
          <span>⚠️ Kết quả này thuộc bản code trước. Hãy nhấn Chạy hoặc Nộp chấm điểm lại để kiểm tra code mới.</span>
        </div>
      )}

      {/* Console Tab Panels */}
      {!collapsed && (
        <div className="min-h-0 flex-1 overflow-auto bg-card" role="tabpanel">
          {/* Tab 1: Input (Stdin Testcase Builder) */}
          {tab === "input" && (
            <div className="flex h-full min-h-32 flex-col p-3.5 space-y-2.5">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <label
                  htmlFor="program-stdin"
                  className="text-xs font-semibold text-foreground flex items-center gap-1.5"
                >
                  <ArrowDownLeft className="h-3.5 w-3.5 text-primary" />
                  <span>
                    Dữ liệu truyền vào <code className="text-primary font-mono">stdin</code> cho hàm{" "}
                    <code className="text-primary font-mono">input()</code>
                  </span>
                </label>

                <div className="flex flex-wrap items-center gap-1.5">
                  {sampleList.map((samp, idx) => (
                    <button
                      key={idx}
                      type="button"
                      className={`rounded-lg border px-2.5 py-1 text-[11px] font-semibold transition-all ${
                        stdin === samp.input
                          ? "border-primary bg-primary/10 text-primary shadow-2xs"
                          : "border-border/80 bg-muted/40 text-muted-foreground hover:border-primary/40 hover:text-foreground"
                      }`}
                      onClick={() => onStdin(samp.input)}
                    >
                      Dùng ví dụ {idx + 1}
                    </button>
                  ))}
                  {stdin && (
                    <button
                      type="button"
                      onClick={() => onStdin("")}
                      className="inline-flex items-center gap-1 rounded-lg border border-border/70 bg-background px-2 py-1 text-[11px] text-muted-foreground hover:text-foreground"
                    >
                      <Eraser size={11} /> Xóa
                    </button>
                  )}
                  {onRunQuick && (
                    <button
                      type="button"
                      onClick={onRunQuick}
                      className="inline-flex items-center gap-1 rounded-lg bg-primary/15 border border-primary/30 px-2.5 py-1 text-[11px] font-bold text-primary hover:bg-primary/20 transition-colors"
                    >
                      <Play size={11} className="fill-current" /> Chạy với Input này
                    </button>
                  )}
                </div>
              </div>

              <textarea
                id="program-stdin"
                spellCheck={false}
                value={stdin}
                onChange={(e) => onStdin(e.target.value)}
                placeholder={
                  example?.input || "Nhập từng dòng dữ liệu đầu vào thử nghiệm tại đây…"
                }
                className="min-h-24 flex-1 resize-none rounded-xl border border-border/80 bg-code-bg p-3 font-mono text-xs leading-relaxed text-foreground outline-none focus:border-primary focus:ring-1 focus:ring-primary/20"
              />
            </div>
          )}

          {/* Tab 2: Output (Terminal Console) */}
          {tab === "output" &&
            (job ? (
              <div className="p-3.5 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-muted-foreground pb-2 border-b border-border/70">
                  <div className="flex items-center gap-2 font-mono font-medium">
                    <Terminal size={14} className="text-primary" />
                    <span>stdout</span>
                    <span className="text-muted-foreground/40">·</span>
                    <span className="font-bold text-foreground">
                      {verdictLabel(job.verdict || job.status)}
                    </span>
                  </div>
                  <div className="flex items-center gap-2.5">
                    {stdin && (
                      <span className="rounded bg-muted px-2 py-0.5 font-mono text-[10px] text-muted-foreground max-w-[200px] truncate">
                        stdin: {stdin.replace(/\n/g, " ↵ ")}
                      </span>
                    )}
                    {job.stdout && (
                      <button
                        type="button"
                        onClick={() => copyOutput(job.stdout || "")}
                        className="inline-flex items-center gap-1 text-[11px] font-semibold text-primary hover:underline"
                      >
                        {copied ? <Check size={11} className="text-emerald-500" /> : <Copy size={11} />}
                        <span>{copied ? "Đã chép" : "Sao chép"}</span>
                      </button>
                    )}
                  </div>
                </div>

                <div className="rounded-xl border border-border/80 bg-code-bg p-3.5 shadow-inner">
                  <pre className="whitespace-pre-wrap break-words font-mono text-xs leading-relaxed text-foreground">
                    {job.stdout ||
                      (busy(job)
                        ? "Chương trình đang chạy trong sandbox cô lập…"
                        : job.status === "cancelled"
                        ? "Chương trình đã được dừng bởi người học."
                        : job.status === "system_error"
                        ? job.error || job.stderr || "Môi trường thực thi chưa sẵn sàng."
                        : "Chương trình chạy xong mà không có dữ liệu in ra màn hình (stdout rỗng).")}
                  </pre>
                </div>

                {/* Inline Error Alert if Run Produced Stderr */}
                {(job.stderr || job.error) && (
                  <div className="rounded-xl border border-destructive/30 bg-destructive/8 p-3 space-y-2">
                    <div className="flex items-center justify-between text-xs font-bold text-destructive">
                      <span className="flex items-center gap-1.5">
                        <AlertCircle size={14} /> Phát hiện lỗi khi chạy ({verdictLabel(job.verdict || job.status)})
                      </span>
                      <button
                        type="button"
                        onClick={() => onTab("errors")}
                        className="text-[11px] underline hover:opacity-80"
                      >
                        Mở tab Lỗi chi tiết
                      </button>
                    </div>
                    <pre className="whitespace-pre-wrap break-words font-mono text-[11px] leading-relaxed text-destructive/90 max-h-28 overflow-auto">
                      {job.stderr || job.error}
                    </pre>
                    <Button
                      size="sm"
                      variant="outline"
                      className="h-7 rounded-lg text-xs font-semibold text-primary border-primary/30 bg-background/80"
                      onClick={onAsk}
                    >
                      <Sparkles size={12} className="mr-1.5" />
                      Nhờ Viva AI phân tích và giải thích lỗi này →
                    </Button>
                  </div>
                )}
              </div>
            ) : (
              <Empty
                icon={Terminal}
                title="Kết quả chạy sẽ hiển thị tại đây"
                text="Nhập dữ liệu ở tab 'Dữ liệu vào' hoặc chọn một Ví dụ mẫu rồi nhấn 'Chạy' (Ctrl+Enter)."
              />
            ))}

          {/* Tab 3: Errors (Traceback & AI Debug Trigger) */}
          {tab === "errors" &&
            (job?.stderr || job?.error ? (
              <div className="p-3.5 space-y-3">
                <div className="flex items-center justify-between text-xs font-bold text-destructive pb-2 border-b border-destructive/20">
                  <div className="flex items-center gap-2">
                    <AlertCircle size={14} />
                    <span>Thông báo lỗi ({verdictLabel(job.verdict || job.status)})</span>
                  </div>
                  <span className="rounded bg-destructive/10 px-2 py-0.5 font-mono text-[10px]">
                    Python Traceback
                  </span>
                </div>
                <div className="rounded-xl border border-destructive/25 bg-destructive/5 p-3.5">
                  <pre className="whitespace-pre-wrap break-words font-mono text-xs leading-relaxed text-destructive">
                    {job.stderr || job.error}
                  </pre>
                </div>
                <Button
                  size="sm"
                  variant="outline"
                  className="rounded-xl text-xs font-semibold text-primary border-primary/30 hover:bg-primary/10"
                  onClick={onAsk}
                >
                  <Sparkles size={13} className="mr-1.5" />
                  Nhờ Viva AI phân tích và giải thích lỗi này →
                </Button>
              </div>
            ) : (
              <Empty
                icon={CheckCircle2}
                title="Không phát hiện lỗi"
                text="Code của bạn hiện không có lỗi biên dịch hay runtime. Nếu kết quả chưa đúng, hãy kiểm tra tab 'Chấm bài'."
              />
            ))}

          {/* Tab 4: Results (Automated Grader Verdict & Test Cases) */}
          {tab === "results" &&
            (job?.type === "submission" || job?.submission_id ? (
              <div className="space-y-3.5 p-3.5">
                {/* Score & Verdict Card */}
                <div
                  className={`flex flex-wrap items-center justify-between gap-4 rounded-2xl border p-4 shadow-xs ${
                    job.score === 100
                      ? "border-emerald-500/35 bg-emerald-500/10"
                      : "border-border/80 bg-muted/30"
                  }`}
                >
                  <div className="flex items-center gap-3.5">
                    <span
                      className={`flex h-11 w-11 shrink-0 items-center justify-center rounded-2xl shadow-sm ${
                        job.score === 100 ? "bg-emerald-500 text-white" : "bg-primary text-white"
                      }`}
                    >
                      {busy(job) ? (
                        <Loader2 size={22} className="animate-spin" />
                      ) : job.score === 100 ? (
                        <Award size={24} />
                      ) : (
                        <FileClock size={22} />
                      )}
                    </span>
                    <div>
                      <p className="text-sm font-extrabold text-foreground flex items-center gap-2">
                        <span>{verdictLabel(job.verdict || job.status)}</span>
                        {job.score === 100 && (
                          <span className="rounded-md bg-emerald-500/20 px-2 py-0.5 text-[10px] font-bold text-emerald-600 dark:text-emerald-400">
                            Accepted
                          </span>
                        )}
                      </p>
                      <p className="mt-0.5 text-xs text-muted-foreground font-medium">
                        {job.score == null
                          ? busy(job)
                            ? "Đang chạy toàn bộ 8 test cases trong sandbox…"
                            : "Chưa có điểm chính thức"
                          : `${job.passed ?? 0}/${job.total ?? 0} test case đạt yêu cầu`}
                      </p>
                    </div>
                  </div>

                  <div className="text-right">
                    <span
                      className={`text-3xl font-extrabold tracking-tight font-mono ${
                        job.score === 100
                          ? "text-emerald-600 dark:text-emerald-400"
                          : "text-foreground"
                      }`}
                    >
                      {job.score ?? "—"}
                    </span>
                    <span className="ml-1 text-xs font-semibold text-muted-foreground">/ 100</span>
                  </div>
                </div>

                {job.total ? (
                  <Progress
                    value={Math.round(((job.passed ?? 0) / job.total) * 100)}
                    className="h-2 rounded-full"
                  />
                ) : null}

                {job.score === 100 && nextExercise && (
                  <div className="rounded-2xl border border-emerald-500/30 bg-emerald-500/10 p-3.5 space-y-2.5 animate-in fade-in duration-300">
                    <div className="flex items-center gap-2 text-xs font-bold text-emerald-800 dark:text-emerald-300">
                      <Sparkles className="h-4 w-4 text-emerald-500" />
                      <span>Chúc mừng! Bạn đã hoàn thành xuất sắc bài tập này! 🎉</span>
                    </div>
                    <p className="text-xs text-muted-foreground leading-relaxed">
                      Thuật toán đã vượt qua toàn bộ test case công khai và test case ẩn. Hãy tiếp tục chinh phục bài tiếp theo!
                    </p>
                    <Button
                      asChild
                      size="sm"
                      className="w-full rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs shadow-sm"
                    >
                      <Link to={`/lab?exercise=${nextExercise.id}`}>
                        Chuyển sang bài tiếp theo: {nextExercise.title} →
                      </Link>
                    </Button>
                  </div>
                )}

                {job.status === "system_error" && (
                  <p className="text-xs text-destructive rounded-lg bg-destructive/10 p-3">
                    {job.error ||
                      job.stderr ||
                      "Hệ thống chưa hoàn tất việc chấm bài. Kết quả này không tính là 0 điểm."}
                  </p>
                )}

                {/* Public Test Cases Breakdown */}
                <div className="space-y-2">
                  <p className="text-xs font-bold text-foreground">
                    Chi tiết các trường hợp kiểm thử công khai:
                  </p>
                  {job.test_results?.map((test, i) => (
                    <details
                      key={test.id || i}
                      open={!test.passed || i === 0}
                      className="rounded-xl border border-border/80 bg-background overflow-hidden shadow-2xs"
                    >
                      <summary className="flex cursor-pointer list-none items-center gap-2.5 px-3.5 py-2 text-xs font-semibold hover:bg-muted/30 transition-colors">
                        {test.passed ? (
                          <CheckCircle2 size={15} className="text-emerald-500 shrink-0" />
                        ) : (
                          <XCircle size={15} className="text-destructive shrink-0" />
                        )}
                        <span>Test case công khai #{i + 1}</span>
                        {(test.time_ms ?? test.elapsed_ms) != null && (
                          <span className="font-mono text-[10px] font-normal text-muted-foreground">
                            ({test.time_ms ?? test.elapsed_ms} ms)
                          </span>
                        )}
                        <span
                          className={`ml-auto rounded px-2 py-0.5 text-[10px] font-bold font-mono ${
                            test.passed
                              ? "bg-emerald-500/10 text-emerald-600 dark:text-emerald-400"
                              : "bg-destructive/10 text-destructive"
                          }`}
                        >
                          {test.passed
                            ? "Đạt"
                            : verdictLabel(test.verdict || test.status) || "Chưa đạt"}
                        </span>
                        <ChevronRight size={13} className="text-muted-foreground" />
                      </summary>

                      <div className="grid grid-cols-1 gap-2 border-t border-border/80 p-3 font-mono text-[11px] sm:grid-cols-3 bg-code-bg">
                        {[
                          { label: "Input (stdin)", text: test.input },
                          { label: "Đầu ra mong đợi", text: test.expected_output },
                          {
                            label: "Đầu ra thực tế",
                            text: test.actual_output ?? test.stdout ?? test.stderr
                          }
                        ].map((field) => (
                          <div key={field.label} className="space-y-1">
                            <p className="font-sans text-[10px] font-semibold text-muted-foreground uppercase">
                              {field.label}:
                            </p>
                            <pre className="whitespace-pre-wrap break-words rounded-lg bg-background p-2 border border-border/70 text-xs">
                              {field.text || "(rỗng)"}
                            </pre>
                          </div>
                        ))}
                      </div>
                    </details>
                  ))}
                </div>

                {/* Hidden Test Cases Shield */}
                {job.hidden_summary && (
                  <div className="rounded-xl border border-dashed border-border px-3.5 py-2.5 text-xs text-muted-foreground flex items-center justify-between bg-muted/20">
                    <span className="flex items-center gap-2">
                      <ShieldCheck size={15} className="text-primary" />
                      <span>Bộ kiểm thử bảo mật (Test cases ẩn chống học vẹt):</span>
                    </span>
                    <span className="font-mono font-bold text-foreground">
                      {job.hidden_summary.passed}/{job.hidden_summary.total} test đạt
                    </span>
                  </div>
                )}

                {job.score != null && job.type === "submission" && <VivaPanel job={job} />}

                {job.score != null && (
                  <Button
                    variant="outline"
                    size="sm"
                    className="w-full rounded-xl text-xs font-semibold text-primary border-primary/30 hover:bg-primary/10"
                    onClick={onAsk}
                  >
                    <Sparkles size={13} className="mr-1.5" />
                    {job.score === 100
                      ? "Hỏi Trợ lý Viva AI về độ phức tạp và cách tối ưu thuật toán"
                      : "Nhờ Trợ lý Viva AI gợi ý tại sao chưa qua hết các test case"}
                  </Button>
                )}
              </div>
            ) : (
              <Empty
                icon={FileClock}
                title="Sẵn sàng nộp chấm điểm?"
                text="Nhấn nút 'Nộp chấm điểm' trên thanh công cụ để chấm toàn bộ 8 test cases (công khai & ẩn) theo thang điểm 0–100."
              />
            ))}

          {/* Tab 5: Progressive 3-Level Hints in Terminal (Cấp 1 -> Cấp 2 -> Cấp 3 AI Auto-Code & Run) */}
          {tab === "hints" && (
            <div className="p-3.5 space-y-3">
              {/* 3-Level Selector Pills */}
              <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-border/80 bg-muted/25 p-2">
                <div className="flex flex-wrap items-center gap-1.5">
                  <button
                    type="button"
                    onClick={() => onHintLevel?.(1)}
                    className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-bold transition-all ${
                      hintLevel === 1
                        ? "bg-amber-500 text-white shadow-xs"
                        : "bg-card text-muted-foreground hover:text-foreground border border-border/70"
                    }`}
                  >
                    <Lightbulb className="h-3.5 w-3.5" />
                    <span>Gợi ý 1: Định hướng tư duy</span>
                  </button>

                  <button
                    type="button"
                    onClick={() => onHintLevel?.(2)}
                    className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-bold transition-all ${
                      hintLevel === 2
                        ? "bg-cyan-600 text-white shadow-xs"
                        : "bg-card text-muted-foreground hover:text-foreground border border-border/70"
                    }`}
                  >
                    <Compass className="h-3.5 w-3.5" />
                    <span>Gợi ý 2: Thuật toán sâu hơn</span>
                  </button>

                  <button
                    type="button"
                    onClick={() => onHintLevel?.(3)}
                    className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-bold transition-all ${
                      hintLevel === 3
                        ? "bg-gradient-primary text-white shadow-xs"
                        : "bg-card text-primary hover:bg-primary/10 border border-primary/30"
                    }`}
                  >
                    <Wand2 className="h-3.5 w-3.5" />
                    <span>Gợi ý 3: AI viết Code mẫu & Chạy</span>
                  </button>
                </div>

                <span className="hidden sm:inline-flex items-center gap-1 rounded-md bg-background/80 px-2 py-1 text-[10px] font-semibold text-muted-foreground border border-border/60">
                  Đang mở: Cấp độ {hintLevel}/3
                </span>
              </div>

              {!hintGuide ? (
                <div className="flex items-center justify-center p-6 text-xs text-muted-foreground">
                  <Loader2 className="mr-2 h-4 w-4 animate-spin text-primary" />
                  Đang tải dữ liệu gợi ý 3 cấp độ...
                </div>
              ) : (
                <>
                  {/* LEVEL 1: BASIC ORIENTATION */}
                  {hintLevel === 1 && (
                    <div className="rounded-2xl border border-amber-500/30 bg-amber-500/5 p-4 space-y-3">
                      <div className="flex items-start justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-amber-500/20 text-amber-600 dark:text-amber-400 font-bold text-xs">
                            1
                          </span>
                          <div>
                            <h4 className="text-xs font-extrabold text-foreground">
                              {hintGuide.level_1.title}
                            </h4>
                            <p className="text-[11px] text-muted-foreground">
                              Dành cho sinh viên chưa hiểu rõ yêu cầu đề bài và hướng tiếp cận ban đầu
                            </p>
                          </div>
                        </div>
                      </div>

                      <div className="rounded-xl border border-amber-500/25 bg-card p-3 text-xs leading-relaxed text-foreground font-medium">
                        💡 <strong>Ý tưởng cốt lõi:</strong> {hintGuide.level_1.summary}
                      </div>

                      <ul className="space-y-1.5 pl-4 list-disc text-xs text-muted-foreground">
                        {hintGuide.level_1.details.map((d, idx) => (
                          <li key={idx} className="leading-relaxed">
                            {d}
                          </li>
                        ))}
                      </ul>

                      <div className="flex justify-end pt-1">
                        <Button
                          size="sm"
                          variant="outline"
                          onClick={() => onHintLevel?.(2)}
                          className="h-7 rounded-lg text-xs font-bold border-cyan-500/40 text-cyan-600 dark:text-cyan-400 hover:bg-cyan-500/10"
                        >
                          Vẫn chưa rõ cách cài đặt? Xem Gợi ý Cấp 2 (Sâu hơn) →
                        </Button>
                      </div>
                    </div>
                  )}

                  {/* LEVEL 2: DEEPER ALGORITHMIC STEPS */}
                  {hintLevel === 2 && (
                    <div className="rounded-2xl border border-cyan-500/30 bg-cyan-500/5 p-4 space-y-3">
                      <div className="flex items-center gap-2">
                        <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-cyan-500/20 text-cyan-600 dark:text-cyan-400 font-bold text-xs">
                          2
                        </span>
                        <div>
                          <h4 className="text-xs font-extrabold text-foreground">
                            {hintGuide.level_2.title}
                          </h4>
                          <p className="text-[11px] text-muted-foreground">
                            Phân rã từng bước giải thuật và lưu ý các trường hợp đặc biệt
                          </p>
                        </div>
                      </div>

                      <div className="grid gap-2 sm:grid-cols-3">
                        {hintGuide.level_2.steps.map((step, idx) => (
                          <div
                            key={idx}
                            className="rounded-xl border border-border/80 bg-card p-3 text-xs leading-relaxed text-foreground shadow-2xs"
                          >
                            <span className="inline-block mb-1 rounded bg-cyan-500/15 px-1.5 py-0.5 text-[10px] font-bold text-cyan-600 dark:text-cyan-400">
                              Bước {idx + 1}
                            </span>
                            <p className="text-muted-foreground">{step}</p>
                          </div>
                        ))}
                      </div>

                      <div className="rounded-xl border border-amber-500/25 bg-amber-500/10 px-3 py-2 text-xs text-amber-700 dark:text-amber-300">
                        ⚠️ <strong>Lưu ý trường hợp biên:</strong> {hintGuide.level_2.edge_case_tip}
                      </div>

                      <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
                        <Button
                          size="sm"
                          variant="ghost"
                          onClick={() => onHintLevel?.(1)}
                          className="h-7 rounded-lg text-xs"
                        >
                          ← Quay lại Gợi ý 1
                        </Button>
                        <Button
                          size="sm"
                          onClick={() => onHintLevel?.(3)}
                          className="h-7 rounded-lg text-xs font-bold bg-gradient-primary text-white"
                        >
                          <Wand2 className="mr-1.5 h-3.5 w-3.5" />
                          Chuyển sang Gợi ý Cấp 3: AI tự động viết Code mẫu & Chạy →
                        </Button>
                      </div>
                    </div>
                  )}

                  {/* LEVEL 3: AI AUTO-WRITE SAMPLE CODE & RUN */}
                  {hintLevel === 3 && (
                    <div className="rounded-2xl border border-primary/35 bg-primary/5 p-4 space-y-3">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-primary text-white font-bold text-xs shadow-xs">
                            3
                          </span>
                          <div>
                            <h4 className="text-xs font-extrabold text-foreground">
                              {hintGuide.level_3.title}
                            </h4>
                            <p className="text-[11px] text-muted-foreground">
                              {hintGuide.level_3.summary}
                            </p>
                          </div>
                        </div>

                        <div className="flex flex-wrap items-center gap-2">
                          {onInsertSampleCode && (
                            <Button
                              size="sm"
                              variant="outline"
                              disabled={isTypingSample || busy(job)}
                              onClick={() => onInsertSampleCode(hintGuide.level_3.sample_code)}
                              className="h-8 rounded-xl text-xs font-semibold bg-card"
                            >
                              Chỉ điền Code mẫu vào Editor
                            </Button>
                          )}

                          {onAutoWriteAndRun && (
                            <Button
                              size="sm"
                              disabled={isTypingSample || busy(job)}
                              onClick={() =>
                                onAutoWriteAndRun(
                                  hintGuide.level_3.sample_code,
                                  hintGuide.level_3.sample_stdin
                                )
                              }
                              className="h-8 rounded-xl text-xs font-bold bg-gradient-primary text-white shadow-sm hover:opacity-95"
                            >
                              {isTypingSample ? (
                                <>
                                  <Loader2 className="mr-1.5 h-3.5 w-3.5 animate-spin" />
                                  AI đang gõ code mẫu...
                                </>
                              ) : (
                                <>
                                  <Play className="mr-1.5 h-3.5 w-3.5 fill-current" />
                                  AI Tự động viết Code mẫu & Chạy thử ngay
                                </>
                              )}
                            </Button>
                          )}
                        </div>
                      </div>

                      <div className="rounded-xl border border-border/80 overflow-hidden bg-code-bg">
                        <div className="flex items-center justify-between border-b border-border/70 bg-muted/40 px-3 py-1.5 text-[11px] font-mono text-muted-foreground">
                          <span>solution_sample.py (Code mẫu có chú thích)</span>
                          <button
                            type="button"
                            onClick={() => copyOutput(hintGuide.level_3.sample_code)}
                            className="inline-flex items-center gap-1 text-[11px] font-sans font-semibold text-primary hover:underline"
                          >
                            {copied ? <Check size={12} /> : <Copy size={12} />}
                            {copied ? "Đã chép" : "Sao chép code"}
                          </button>
                        </div>
                        <pre className="p-3 font-mono text-xs leading-relaxed whitespace-pre-wrap break-words text-foreground">
                          {hintGuide.level_3.sample_code}
                        </pre>
                      </div>

                      {hintGuide.level_3.sample_stdin && (
                        <div className="grid gap-2 sm:grid-cols-2 text-xs">
                          <div className="rounded-lg border border-border/70 bg-card p-2.5">
                            <span className="text-[10px] font-bold uppercase text-muted-foreground">
                              Input chạy thử tự động:
                            </span>
                            <pre className="mt-1 font-mono text-[11px] text-foreground">
                              {hintGuide.level_3.sample_stdin}
                            </pre>
                          </div>
                          <div className="rounded-lg border border-border/70 bg-card p-2.5">
                            <span className="text-[10px] font-bold uppercase text-muted-foreground">
                              Output mẫu mong đợi:
                            </span>
                            <pre className="mt-1 font-mono text-[11px] text-emerald-600 dark:text-emerald-400">
                              {hintGuide.level_3.expected_output}
                            </pre>
                          </div>
                        </div>
                      )}
                    </div>
                  )}
                </>
              )}
            </div>
          )}

          {/* Tab 6: History (Submission Log) */}
          {tab === "history" &&
            (historyLoading ? (
              <div className="flex justify-center p-8">
                <Loader2 className="animate-spin text-muted-foreground" size={20} />
              </div>
            ) : submissions.length ? (
              <div className="divide-y divide-border/70">
                {submissions.map((submission, idx) => (
                  <button
                    key={submission.submission_id || submission.id || idx}
                    onClick={() => onViewSubmission(submission.submission_id || submission.id)}
                    className="flex w-full items-center gap-4 px-4 py-3 text-left hover:bg-muted/40 transition-colors"
                  >
                    <span
                      className={`w-14 font-mono text-sm font-extrabold ${
                        submission.score === 100
                          ? "text-emerald-600 dark:text-emerald-400"
                          : "text-foreground"
                      }`}
                    >
                      {submission.score ?? "—"}
                      <span className="text-[10px] font-normal text-muted-foreground">/100</span>
                    </span>
                    <div className="flex-1 min-w-0">
                      <p className="text-xs font-bold text-foreground truncate">
                        {verdictLabel(submission.verdict || submission.status)}
                      </p>
                      <p className="mt-0.5 text-[10px] text-muted-foreground">
                        {submission.created_at
                          ? new Date(submission.created_at).toLocaleString("vi-VN")
                          : ""}{" "}
                        · Phiên bản #{submission.exercise_version || 1}
                      </p>
                    </div>
                    <span className="text-[11px] font-semibold text-primary flex items-center gap-1">
                      Xem lại <ChevronRight size={13} />
                    </span>
                  </button>
                ))}
              </div>
            ) : (
              <Empty
                icon={FileClock}
                title="Chưa có lịch sử nộp bài"
                text="Mọi lần nộp chấm điểm của bạn sẽ được lưu lại tại đây kèm mã nguồn và kết quả chi tiết."
              />
            ))}
        </div>
      )}
    </section>
  );
}

function Empty({
  icon: Icon,
  title,
  text
}: {
  icon: React.ElementType;
  title: string;
  text: string;
}) {
  return (
    <div className="flex h-full min-h-32 flex-col items-center justify-center px-6 py-6 text-center space-y-2">
      <div className="flex h-10 w-10 items-center justify-center rounded-2xl bg-muted/60 text-muted-foreground">
        <Icon size={20} strokeWidth={1.6} />
      </div>
      <p className="text-xs font-bold text-foreground">{title}</p>
      <p className="max-w-xs text-[11px] leading-relaxed text-muted-foreground">{text}</p>
    </div>
  );
}
