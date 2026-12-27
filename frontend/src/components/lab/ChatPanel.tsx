import { useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";

// Mô hình đôi khi trả công thức dạng LaTeX ($1 \times 2$); giao diện chưa dựng LaTeX nên đổi sang ký tự thường.
const LATEX: [RegExp, string][] = [
  [/\\times(?![a-zA-Z])/g, "×"], [/\\le(?![a-zA-Z])/g, "≤"], [/\\ge(?![a-zA-Z])/g, "≥"], [/\\neq(?![a-zA-Z])/g, "≠"],
  [/\\cdot(?![a-zA-Z])/g, "·"], [/\\l?dots(?![a-zA-Z])/g, "…"], [/\\to(?![a-zA-Z])/g, "→"],
];
function plainMath(text: string) {
  return text.replace(/(?<![\w`])\$([^$\n`]{1,80})\$(?![\w`])/g, (_, expr: string) =>
    LATEX.reduce((acc, [pattern, symbol]) => acc.replace(pattern, symbol), expr).replace(/[{}]/g, ""));
}
import {
  ArrowUp,
  BookOpen,
  Bug,
  Check,
  Copy,
  GraduationCap,
  Lightbulb,
  Loader2,
  MessageCircle,
  PanelRightClose,
  PictureInPicture2,
  Plus,
  RefreshCcw,
  Sparkles,
  User,
  X
} from "lucide-react";
import { Button } from "@/components/ui/button";
import {
  fetchConversations,
  fetchMessages,
  sendTutorMessage,
  type ChatMessage,
  type ExecutionJob,
  type Source
} from "@/services/apiService";

function CopyCode({ children }: { children: React.ReactNode }) {
  const [copied, setCopied] = useState(false);
  return (
    <div className="relative my-2.5 overflow-hidden rounded-xl border border-border/80 bg-code-bg shadow-2xs">
      <div className="flex items-center justify-between border-b border-border/70 bg-muted/45 px-3 py-1 text-[10px] text-muted-foreground font-mono">
        <span className="font-semibold text-primary">python</span>
        <button
          type="button"
          className="flex items-center gap-1 text-[10px] text-muted-foreground hover:text-foreground transition-colors"
          title="Sao chép code"
          aria-label="Sao chép code"
          onClick={async () => {
            try {
              await navigator.clipboard.writeText(String(children).replace(/\n$/, ""));
              setCopied(true);
              window.setTimeout(() => setCopied(false), 1500);
            } catch {
              setCopied(false);
            }
          }}
        >
          {copied ? <Check size={11} className="text-emerald-500" /> : <Copy size={11} />}
          <span>{copied ? "Đã sao chép" : "Sao chép"}</span>
        </button>
      </div>
      <pre className="overflow-auto p-3 text-[11px] leading-relaxed font-mono">
        <code>{children}</code>
      </pre>
    </div>
  );
}

function SourceLinks({ sources }: { sources: Source[] }) {
  return (
    <div className="mt-2.5 flex flex-wrap items-center gap-1.5 pt-2 border-t border-border/60">
      <span className="text-[10px] font-semibold text-muted-foreground flex items-center gap-1">
        <BookOpen size={10} className="text-primary" /> Nguồn học liệu BM25:
      </span>
      {sources.slice(0, 3).map((source, i) => {
        const url = source.url || source.source_url;
        const safeUrl = url && /^(https?:\/\/|\/documents)/.test(url) ? url : undefined;
        return safeUrl ? (
          <a
            key={source.id || i}
            href={safeUrl}
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-1 rounded-md border border-primary/25 bg-primary/8 px-2 py-0.5 text-[10px] font-semibold text-primary hover:bg-primary/15 transition-colors"
          >
            {source.title}
          </a>
        ) : (
          <span
            key={source.id || i}
            title={source.content}
            className="inline-flex items-center gap-1 rounded-md border border-border bg-muted/50 px-2 py-0.5 text-[10px] text-muted-foreground"
          >
            {source.title}
          </span>
        );
      })}
    </div>
  );
}

export function ChatPanel({
  exerciseId,
  exerciseTitle,
  code,
  job,
  request,
  onClose,
  docked = true,
  onToggleDock
}: {
  exerciseId: string;
  exerciseTitle?: string;
  code: string;
  job: ExecutionJob | null;
  request?: { mode: string; stamp: number };
  onClose?: () => void;
  docked?: boolean;
  onToggleDock?: () => void;
}) {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [conversationId, setConversationId] = useState<string>();
  const [input, setInput] = useState("");
  const [mode, setMode] = useState("explain");
  const [hintLevel, setHintLevel] = useState(1);
  const [loading, setLoading] = useState(false);
  const [historyLoading, setHistoryLoading] = useState(true);
  const [error, setError] = useState("");
  const [retry, setRetry] = useState<{ message: string; mode: string; requestId: string }>();

  const bottom = useRef<HTMLDivElement>(null);
  const activeExercise = useRef(exerciseId);
  const busy = useRef(false);
  activeExercise.current = exerciseId;

  useEffect(() => {
    let ignore = false;
    setMessages([]);
    setConversationId(undefined);
    setError("");
    setInput("");
    setHintLevel(1);
    setHistoryLoading(true);
    setRetry(undefined);

    fetchConversations(exerciseId)
      .then(async (list) => {
        const first = list[0];
        if (first) {
          const history = await fetchMessages(first.id);
          if (!ignore) {
            setConversationId(first.id);
            setMessages(history);
          }
        }
      })
      .catch((e) => {
        if (!ignore) setError(e.message);
      })
      .finally(() => {
        if (!ignore) setHistoryLoading(false);
      });

    return () => {
      ignore = true;
    };
  }, [exerciseId]);

  useEffect(() => {
    bottom.current?.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }, [messages, loading]);

  const send = async (text: string, selectedMode = mode, repeated?: { requestId: string }) => {
    if (!text.trim() || busy.current || historyLoading) return;
    busy.current = true;
    setLoading(true);
    setError("");
    const currentExercise = exerciseId;
    const requestId = repeated?.requestId || crypto.randomUUID();

    if (!repeated) {
      setMessages((old) => [...old, { role: "user", content: text }]);
    }
    setInput("");

    try {
      const result = await sendTutorMessage({
        message: text,
        code,
        exercise_id: exerciseId,
        conversation_id: conversationId,
        mode: selectedMode,
        hint_level: hintLevel,
        request_id: requestId
      });

      if (activeExercise.current !== currentExercise) return;
      setConversationId(result.conversation_id);
      setMessages((old) => [
        ...old,
        {
          role: "assistant",
          content: result.response,
          sources: result.sources || [],
          provider: result.provider
        }
      ]);
      setRetry(undefined);
      if (selectedMode === "hint") setHintLevel((level) => Math.min(3, level + 1));
    } catch (e) {
      if (activeExercise.current === currentExercise) {
        setError(
          e instanceof Error ? e.message : "Trợ lý AI chưa phản hồi được. Vui lòng thử lại."
        );
        setRetry({ message: text, mode: selectedMode, requestId });
      }
    } finally {
      busy.current = false;
      setLoading(false);
    }
  };

  const handledStamp = useRef<number>(0);

  useEffect(() => {
    if (!request?.stamp || historyLoading || handledStamp.current === request.stamp) return;
    handledStamp.current = request.stamp;
    setMode(request.mode);
    const isSub = job && (job.type === "submission" || job.submission_id) && job.score != null;
    const autoPrompt =
      request.mode === "hint"
        ? "Cho mình một gợi ý để tiếp tục bài này, đừng đưa lời giải hoàn chỉnh."
        : isSub && job?.score === 100
        ? "Mình vừa nộp bài đạt 100/100 (Accepted). Hãy nhận xét ngắn gọn độ phức tạp thuật toán và chất lượng code của mình (mình sẽ trả lời phần vấn đáp Code Viva ở khung Kết quả)."
        : isSub
        ? `Mình vừa nộp bài đạt ${job?.score}/100 (${job?.verdict}). Giúp mình phân tích nguyên nhân code hiện tại chưa qua hết các test case và gợi ý bước sửa tiếp theo.`
        : "Giúp mình phân tích code hiện tại và chỉ ra bước tiếp theo cần kiểm tra.";
    void send(autoPrompt, request.mode);
  }, [request?.stamp, historyLoading, job]);

  const lineCount = code ? code.split("\n").length : 0;

  return (
    <section className="flex h-full min-h-0 flex-col bg-card" aria-label="Trợ lý học tập AI">
      {/* Header */}
      <div className="flex h-11 shrink-0 items-center justify-between border-b border-border/80 px-3.5 bg-muted/25">
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="relative flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-gradient-primary text-white shadow-xs">
            <Sparkles size={14} />
            <span className="absolute -bottom-0.5 -right-0.5 h-2 w-2 rounded-full border border-card bg-emerald-500" />
          </div>
          <div className="min-w-0">
            <h2 className="text-xs font-bold text-foreground truncate">Gia sư Socratic Viva AI</h2>
            <p className="text-[10px] text-muted-foreground truncate">
              {exerciseTitle ? `Ngữ cảnh: ${exerciseTitle}` : "Hỗ trợ tư duy · Không giải bài hộ"}
            </p>
          </div>
        </div>

        <div className="flex items-center gap-1 shrink-0">
          <Button
            variant="ghost"
            size="icon"
            className="h-7 w-7 rounded-lg text-muted-foreground hover:bg-muted hover:text-foreground"
            title="Cuộc hội thoại mới"
            aria-label="Cuộc hội thoại mới"
            disabled={loading}
            onClick={() => {
              setConversationId(undefined);
              setMessages([]);
              setError("");
              setRetry(undefined);
              setHintLevel(1);
            }}
          >
            <Plus size={14} />
          </Button>

          {onToggleDock && (
            <Button
              variant="ghost"
              size="icon"
              className="hidden lg:inline-flex h-7 w-7 rounded-lg text-muted-foreground hover:bg-muted hover:text-foreground"
              title={docked ? "Chuyển sang cửa sổ nổi" : "Ghim vào cột phải IDE"}
              aria-label={docked ? "Chuyển sang cửa sổ nổi" : "Ghim vào cột phải IDE"}
              onClick={onToggleDock}
            >
              <PictureInPicture2 size={14} />
            </Button>
          )}

          {onClose && (
            <Button
              variant="ghost"
              size="icon"
              className="h-7 w-7 rounded-lg text-muted-foreground hover:bg-muted hover:text-foreground"
              title="Thu nhỏ khung chat"
              aria-label="Thu nhỏ khung chat"
              onClick={onClose}
            >
              {docked ? <PanelRightClose size={14} /> : <X size={14} />}
            </Button>
          )}
        </div>
      </div>

      {/* Mode Switcher Tabs + Active Context Pill */}
      <div className="shrink-0 border-b border-border/80 bg-muted/20 p-2 space-y-1.5">
        <div className="flex gap-1 rounded-xl bg-background/80 p-1 border border-border/70">
          {[
            { id: "explain", label: "Giải thích khái niệm", icon: BookOpen },
            { id: "debug", label: "Phân tích lỗi", icon: Bug }
          ].map((option) => {
            const Icon = option.icon;
            return (
              <button
                key={option.id}
                type="button"
                onClick={() => setMode(option.id)}
                aria-pressed={mode === option.id}
                className={`flex flex-1 items-center justify-center gap-1 rounded-lg px-2 py-1.5 text-[11px] font-bold transition-all ${
                  mode === option.id
                    ? "bg-primary text-primary-foreground shadow-xs"
                    : "text-muted-foreground hover:bg-muted/60 hover:text-foreground"
                }`}
              >
                <Icon size={12} />
                <span>{option.label}</span>
              </button>
            );
          })}
        </div>

        <div className="flex items-center justify-between px-1 text-[10px] text-muted-foreground">
          <span className="truncate">
            📎 Đang đồng bộ: <strong className="text-foreground">main.py ({lineCount} dòng)</strong>
            {job?.verdict ? ` · ${job.verdict}` : ""}
          </span>
          <span className="font-mono text-[9px] text-primary font-semibold">BM25 + AST</span>
        </div>
      </div>

      {/* Chat Messages Body */}
      <div
        className="min-h-0 flex-1 overflow-y-auto p-3.5 space-y-3.5"
        aria-live="polite"
        role="log"
      >
        {historyLoading ? (
          <div className="flex items-center justify-center gap-2 py-14 text-xs text-muted-foreground">
            <Loader2 size={16} className="animate-spin text-primary" />
            <span>Đang đồng bộ lịch sử hội thoại…</span>
          </div>
        ) : messages.length === 0 ? (
          <div className="flex h-full min-h-56 flex-col items-center justify-center text-center px-3 space-y-3.5">
            <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-gradient-hero text-primary border border-primary/20 shadow-xs">
              <GraduationCap size={24} strokeWidth={1.75} />
            </div>
            <div>
              <h3 className="text-xs font-extrabold text-foreground">
                Gia sư Socratic sẵn sàng hỗ trợ!
              </h3>
              <p className="mt-1 text-[11px] text-muted-foreground leading-relaxed max-w-xs">
                Viva AI đã đọc đề bài, mã nguồn <code className="font-mono text-primary">main.py</code> và kết quả chạy của bạn. Chọn nhanh một tác vụ bên dưới:
              </p>
            </div>

            <div className="w-full space-y-1.5 pt-1">
              {[
                {
                  q: "Giải thích yêu cầu và quy luật Input/Output của bài này",
                  m: "explain"
                },
                {
                  q: "Phân tích code hiện tại của mình xem có lỗi cú pháp hay logic không",
                  m: "debug"
                },
                {
                  q: "Cách đọc dữ liệu đầu vào bằng input() và map() trong Python?",
                  m: "explain"
                }
              ].map((item) => (
                <button
                  key={item.q}
                  type="button"
                  className="flex w-full items-center gap-2 rounded-xl border border-border/80 bg-background px-3 py-2 text-left text-[11px] font-medium text-foreground transition-all hover:border-primary/50 hover:bg-primary/5 shadow-2xs"
                  onClick={() => {
                    setMode(item.m);
                    void send(item.q, item.m);
                  }}
                >
                  <MessageCircle size={12} className="shrink-0 text-primary" />
                  <span className="line-clamp-1">{item.q}</span>
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="space-y-3.5">
            {messages.map((message, i) => (
              <div key={message.id || i} className={message.role === "user" ? "ml-5" : "mr-1"}>
                <div
                  className={`mb-1 flex items-center gap-1.5 text-[10px] font-bold ${
                    message.role === "user" ? "justify-end text-muted-foreground" : "text-primary"
                  }`}
                >
                  {message.role === "assistant" ? <Sparkles size={11} /> : <User size={11} />}
                  <span>{message.role === "user" ? "Bạn" : "Viva AI"}</span>
                  {message.provider === "gemini" && (
                    <span className="ml-1 rounded bg-emerald-500/15 border border-emerald-500/30 px-1.5 py-0.2 font-semibold text-[9px] text-emerald-600 dark:text-emerald-400">
                      Gemini AI Agent
                    </span>
                  )}
                  {message.provider && /local|knowledge|offline/i.test(message.provider) && (
                    <span className="ml-1 rounded bg-muted px-1.5 py-0.2 font-normal text-[9px] text-muted-foreground">
                      Học liệu nội bộ
                    </span>
                  )}
                </div>

                <div
                  className={`rounded-2xl p-3 text-xs leading-relaxed shadow-2xs ${
                    message.role === "user"
                      ? "rounded-tr-xs bg-primary text-primary-foreground font-medium"
                      : "rounded-tl-xs bg-muted/35 border border-border/80 text-foreground"
                  }`}
                >
                  <div className="chat-markdown break-words">
                    <ReactMarkdown
                      components={{
                        pre: ({ children }) => <>{children}</>,
                        code: ({ className, children }) =>
                          className || String(children).includes("\n") ? (
                            <CopyCode>{children}</CopyCode>
                          ) : (
                            <code className="rounded bg-background/80 px-1.5 py-0.5 font-mono text-[11px] text-primary font-semibold">
                              {children}
                            </code>
                          ),
                        a: ({ href, children }) => (
                          <a
                            href={href}
                            target="_blank"
                            rel="noreferrer"
                            className="text-primary underline font-medium"
                          >
                            {children}
                          </a>
                        )
                      }}
                    >
                      {plainMath(message.content)}
                    </ReactMarkdown>
                  </div>
                  {!!message.sources?.length && <SourceLinks sources={message.sources} />}
                </div>
              </div>
            ))}
          </div>
        )}

        {loading && (
          <div className="flex items-center gap-2 rounded-xl bg-muted/40 p-2.5 text-xs text-muted-foreground border border-border/70">
            <Loader2 size={14} className="animate-spin text-primary" />
            <span>Viva AI đang phân tích bài toán và mã nguồn của bạn…</span>
          </div>
        )}

        {error && (
          <div className="rounded-xl border border-destructive/25 bg-destructive/5 p-3 text-xs text-destructive space-y-2">
            <p>{error}</p>
            {retry && (
              <Button
                size="sm"
                variant="outline"
                className="h-7 text-xs font-semibold text-destructive border-destructive/30"
                onClick={() => void send(retry.message, retry.mode, { requestId: retry.requestId })}
                disabled={loading}
              >
                <RefreshCcw size={12} className="mr-1" />
                Thử gửi lại
              </Button>
            )}
          </div>
        )}

        <div ref={bottom} />
      </div>

      {/* Quick Action Bar Above Input */}
      <div className="flex shrink-0 items-center gap-1.5 overflow-x-auto border-t border-border/60 bg-muted/15 px-3 py-1.5">
        <button
          type="button"
          disabled={loading || historyLoading}
          onClick={() => {
            setMode("explain");
            void send("Giải thích khái niệm Python cần dùng cho bài tập này.", "explain");
          }}
          className="shrink-0 inline-flex items-center gap-1 rounded-lg border border-border/80 bg-card px-2 py-1 text-[10px] font-bold text-foreground hover:border-primary/40 hover:text-primary transition-colors"
        >
          <BookOpen size={11} /> Giải thích lý thuyết
        </button>

        <button
          type="button"
          disabled={loading || historyLoading}
          onClick={() => {
            setMode("debug");
            void send("Phân tích lỗi trong code hiện tại của mình và gợi ý cách sửa.", "debug");
          }}
          className="shrink-0 inline-flex items-center gap-1 rounded-lg border border-primary/25 bg-primary/10 px-2 py-1 text-[10px] font-bold text-primary hover:bg-primary/15 transition-colors"
        >
          <Bug size={11} /> Tìm lỗi code
        </button>

        {job?.score != null && (
          <button
            type="button"
            disabled={loading || historyLoading}
            onClick={() =>
              void send(
                `Mình vừa nộp bài được ${job.score}/100. Giúp mình hiểu kết quả và gợi ý bước tiếp theo.`,
                "debug"
              )
            }
            className="shrink-0 inline-flex items-center gap-1 rounded-lg border border-emerald-500/30 bg-emerald-500/10 px-2 py-1 text-[10px] font-bold text-emerald-600 dark:text-emerald-400 hover:bg-emerald-500/20 transition-colors"
          >
            <Sparkles size={11} /> Phân tích điểm {job.score}/100
          </button>
        )}
      </div>

      {/* Input Form */}
      <form
        className="shrink-0 border-t border-border/80 p-2.5 bg-muted/20"
        onSubmit={(e) => {
          e.preventDefault();
          void send(input);
        }}
      >
        <div className="rounded-xl border border-border/80 bg-background p-2 transition-all focus-within:border-primary focus-within:ring-2 focus-within:ring-primary/10 shadow-2xs">
          <textarea
            aria-label="Câu hỏi cho trợ lý AI"
            placeholder="Hỏi Viva về bài hoặc code của bạn…"
            rows={2}
            maxLength={4000}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) {
                e.preventDefault();
                void send(input);
              }
            }}
            className="w-full resize-none bg-transparent px-1.5 py-0.5 text-xs leading-relaxed outline-none placeholder:text-muted-foreground/60"
          />
          <div className="flex items-center justify-between pt-1 px-1">
            <span className="text-[10px] text-muted-foreground">
              Enter gửi · Shift+Enter xuống dòng
            </span>
            <Button
              size="icon"
              type="submit"
              className="h-7 w-7 rounded-lg shadow-xs"
              disabled={loading || historyLoading || !input.trim()}
              aria-label="Gửi câu hỏi"
            >
              {loading ? <Loader2 size={13} className="animate-spin" /> : <ArrowUp size={14} />}
            </Button>
          </div>
        </div>
      </form>
    </section>
  );
}
