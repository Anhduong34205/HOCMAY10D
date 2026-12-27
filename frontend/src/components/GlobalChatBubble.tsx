import { useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";
import { Link } from "react-router-dom";
import {
  ArrowUp,
  BookOpen,
  Code2,
  GraduationCap,
  Loader2,
  MessageCircle,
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
  type Source
} from "@/services/apiService";

export function GlobalChatBubble() {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [conversationId, setConversationId] = useState<string>();
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [historyLoading, setHistoryLoading] = useState(false);
  const [error, setError] = useState("");
  const bottomRef = useRef<HTMLDivElement>(null);
  const busy = useRef(false);

  useEffect(() => {
    if (!isOpen) return;
    let ignore = false;
    if (messages.length === 0 && !conversationId) {
      setHistoryLoading(true);
      fetchConversations()
        .then(async (list) => {
          const globalConv = list.find((c) => !("exercise_id" in c) || !(c as { exercise_id?: string }).exercise_id) || list[0];
          if (globalConv) {
            const history = await fetchMessages(globalConv.id);
            if (!ignore) {
              setConversationId(globalConv.id);
              setMessages(history);
            }
          }
        })
        .catch(() => {})
        .finally(() => {
          if (!ignore) setHistoryLoading(false);
        });
    }
    return () => {
      ignore = true;
    };
  }, [isOpen]);

  useEffect(() => {
    if (isOpen) {
      bottomRef.current?.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }
  }, [messages, loading, isOpen]);

  const send = async (text: string) => {
    if (!text.trim() || busy.current) return;
    busy.current = true;
    setLoading(true);
    setError("");

    setMessages((prev) => [...prev, { role: "user", content: text }]);
    setInput("");

    try {
      const result = await sendTutorMessage({
        message: text,
        conversation_id: conversationId,
        mode: "explain"
      });

      setConversationId(result.conversation_id);
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: result.response,
          sources: result.sources || [],
          provider: result.provider
        }
      ]);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Trợ lý AI chưa phản hồi được. Vui lòng thử lại.");
    } finally {
      busy.current = false;
      setLoading(false);
    }
  };

  return (
    <div className="fixed bottom-6 right-6 z-50 flex flex-col items-end gap-3 pointer-events-none">
      {/* Floating Chat Window Frame */}
      {isOpen && (
        <div
          className="pointer-events-auto w-[420px] max-w-[calc(100vw-2rem)] h-[580px] max-h-[calc(100vh-7.5rem)] rounded-2xl border border-border/80 bg-card shadow-2xl flex flex-col overflow-hidden animate-in fade-in zoom-in-95 duration-200 transition-all ring-1 ring-black/10"
          role="dialog"
          aria-label="Khung trò chuyện Trợ lý Viva AI"
        >
          {/* Header */}
          <div className="flex h-14 shrink-0 items-center justify-between border-b border-border/80 px-4 bg-muted/20">
            <div className="flex items-center gap-3">
              <div className="relative flex h-8 w-8 items-center justify-center rounded-xl bg-gradient-primary text-white shadow-sm">
                <Sparkles size={16} />
                <span className="absolute -bottom-0.5 -right-0.5 h-2.5 w-2.5 rounded-full border-2 border-card bg-emerald-500" />
              </div>
              <div>
                <h2 className="text-xs font-bold text-foreground">Trợ lý Viva AI</h2>
                <p className="text-[10px] text-muted-foreground">Gia sư lập trình trực tuyến</p>
              </div>
            </div>

            <div className="flex items-center gap-1">
              <Button
                variant="ghost"
                size="icon"
                className="h-8 w-8 rounded-lg text-muted-foreground hover:bg-muted"
                title="Cuộc trò chuyện mới"
                aria-label="Cuộc trò chuyện mới"
                disabled={loading}
                onClick={() => {
                  setConversationId(undefined);
                  setMessages([]);
                  setError("");
                }}
              >
                <Plus size={16} />
              </Button>

              <Button
                variant="ghost"
                size="icon"
                className="h-8 w-8 rounded-lg text-muted-foreground hover:bg-muted"
                title="Thu nhỏ khung chat"
                aria-label="Thu nhỏ khung chat"
                onClick={() => setIsOpen(false)}
              >
                <X size={16} />
              </Button>
            </div>
          </div>

          {/* Quick Nav Banner */}
          <div className="flex items-center justify-between px-3.5 py-1.5 bg-primary/5 border-b border-primary/10 text-[11px] text-primary">
            <span>Sẵn sàng hỗ trợ học tập & giải đáp Python</span>
            <Link to="/lab" className="font-semibold underline hover:text-primary/80 flex items-center gap-1">
              <Code2 size={12} /> Vào Lab
            </Link>
          </div>

          {/* Chat Messages Body */}
          <div className="min-h-0 flex-1 overflow-y-auto p-4 space-y-4" aria-live="polite" role="log">
            {historyLoading ? (
              <div className="flex items-center justify-center gap-2 py-16 text-xs text-muted-foreground">
                <Loader2 size={16} className="animate-spin text-primary" />
                <span>Đang kết nối với Trợ lý Viva AI…</span>
              </div>
            ) : messages.length === 0 ? (
              <div className="flex h-full min-h-64 flex-col items-center justify-center text-center px-4 space-y-4">
                <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-gradient-hero text-primary border border-primary/20 shadow-sm">
                  <GraduationCap size={28} strokeWidth={1.75} />
                </div>
                <div>
                  <h3 className="text-sm font-bold text-foreground">Chào mừng bạn đến với VivaCode!</h3>
                  <p className="mt-1 text-xs text-muted-foreground leading-relaxed max-w-xs">
                    Mình là Viva AI. Bạn có thể hỏi mình bất kỳ thắc mắc nào về lập trình Python, cú pháp, giải thuật hoặc lộ trình học.
                  </p>
                </div>

                <div className="w-full space-y-2 pt-2">
                  {[
                    "Bạn có thể giúp gì cho mình?",
                    "Giải thích về vòng lặp for và while",
                    "Cách đọc nhiều số trên 1 dòng với map()",
                    "Gợi ý bài tập nhập môn nên làm trước"
                  ].map((question) => (
                    <button
                      key={question}
                      type="button"
                      className="flex w-full items-center gap-2 rounded-xl border border-border/80 bg-background px-3.5 py-2.5 text-left text-xs font-medium text-foreground transition-all hover:border-primary/50 hover:bg-primary/5 shadow-xs"
                      onClick={() => void send(question)}
                    >
                      <MessageCircle size={13} className="shrink-0 text-primary" />
                      <span>{question}</span>
                    </button>
                  ))}
                </div>
              </div>
            ) : (
              <div className="space-y-4">
                {messages.map((message, i) => (
                  <div key={message.id || i} className={message.role === "user" ? "ml-6" : "mr-2"}>
                    <div
                      className={`mb-1.5 flex items-center gap-1.5 text-[10px] font-bold ${
                        message.role === "user" ? "justify-end text-muted-foreground" : "text-primary"
                      }`}
                    >
                      {message.role === "assistant" ? <Sparkles size={12} /> : <User size={12} />}
                      <span>{message.role === "user" ? "Bạn" : "Viva AI"}</span>
                      {message.provider && /local|knowledge|offline/i.test(message.provider) && (
                        <span className="ml-1 font-normal text-muted-foreground">· Học liệu nội bộ</span>
                      )}
                    </div>

                    <div
                      className={`rounded-2xl p-3.5 text-xs leading-relaxed shadow-xs ${
                        message.role === "user"
                          ? "rounded-tr-xs bg-primary text-primary-foreground font-medium"
                          : "rounded-tl-xs bg-muted/40 border border-border/80 text-foreground"
                      }`}
                    >
                      <div className="chat-markdown break-words">
                        <ReactMarkdown
                          components={{
                            pre: ({ children }) => <>{children}</>,
                            code: ({ className, children }) =>
                              className || String(children).includes("\n") ? (
                                <div className="relative my-2 overflow-hidden rounded-xl border border-border/80 bg-code-bg p-3 font-mono text-[11px]">
                                  <code>{children}</code>
                                </div>
                              ) : (
                                <code className="rounded bg-background/80 px-1.5 py-0.5 font-mono text-[11px] text-primary font-semibold">
                                  {children}
                                </code>
                              ),
                            a: ({ href, children }) => (
                              <a href={href} target="_blank" rel="noreferrer" className="text-primary underline font-medium">
                                {children}
                              </a>
                            )
                          }}
                        >
                          {message.content}
                        </ReactMarkdown>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}

            {loading && (
              <div className="flex items-center gap-2 rounded-xl bg-muted/40 p-3 text-xs text-muted-foreground border border-border/70">
                <Loader2 size={15} className="animate-spin text-primary" />
                <span>Viva AI đang chuẩn bị câu trả lời sư phạm cho bạn…</span>
              </div>
            )}

            {error && (
              <div className="rounded-xl border border-destructive/25 bg-destructive/5 p-3 text-xs text-destructive space-y-2">
                <p>{error}</p>
                <Button
                  size="sm"
                  variant="outline"
                  className="h-7 text-xs font-semibold text-destructive border-destructive/30"
                  onClick={() => {
                    const lastUserMsg = [...messages].reverse().find((m) => m.role === "user");
                    if (lastUserMsg) void send(lastUserMsg.content);
                  }}
                  disabled={loading}
                >
                  <RefreshCcw size={12} className="mr-1" />
                  Thử gửi lại
                </Button>
              </div>
            )}

            <div ref={bottomRef} />
          </div>

          {/* Input Form */}
          <form
            className="shrink-0 border-t border-border/80 p-3.5 bg-muted/20"
            onSubmit={(e) => {
              e.preventDefault();
              void send(input);
            }}
          >
            <div className="rounded-2xl border border-border/80 bg-background p-2 transition-all focus-within:border-primary focus-within:ring-2 focus-within:ring-primary/10 shadow-xs">
              <textarea
                aria-label="Câu hỏi cho trợ lý AI"
                placeholder="Hỏi Viva AI bất cứ điều gì về Python…"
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
                className="w-full resize-none bg-transparent px-2 py-1 text-xs leading-relaxed outline-none placeholder:text-muted-foreground/60"
              />
              <div className="flex items-center justify-between pt-1 px-1">
                <span className="text-[10px] text-muted-foreground">
                  Enter gửi · Shift+Enter xuống dòng
                </span>
                <Button
                  size="icon"
                  type="submit"
                  className="h-7 w-7 rounded-xl shadow-xs"
                  disabled={loading || historyLoading || !input.trim()}
                  aria-label="Gửi câu hỏi"
                >
                  {loading ? <Loader2 size={13} className="animate-spin" /> : <ArrowUp size={14} />}
                </Button>
              </div>
            </div>
          </form>
        </div>
      )}

      {/* Bong bóng chat (Floating Chat Bubble Toggle Button) */}
      <button
        type="button"
        onClick={() => setIsOpen(!isOpen)}
        aria-label="Trợ lý Viva AI"
        aria-expanded={isOpen}
        className={`pointer-events-auto group relative flex h-14 w-14 items-center justify-center rounded-full text-white shadow-xl transition-all duration-300 hover:scale-105 active:scale-95 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary ${
          isOpen
            ? "bg-muted-foreground/80 hover:bg-muted-foreground rotate-90"
            : "bg-gradient-primary hover:shadow-primary/30 hover:shadow-2xl"
        }`}
      >
        {/* Animated Pulse Ring when closed */}
        {!isOpen && (
          <span className="absolute -inset-1 rounded-full bg-primary/30 animate-ping opacity-75" />
        )}

        {isOpen ? (
          <X className="h-6 w-6 transition-transform" />
        ) : (
          <>
            <Sparkles className="h-6 w-6 transition-transform group-hover:scale-110" />
            <span className="absolute -top-0.5 -right-0.5 flex h-4 w-4 items-center justify-center rounded-full bg-emerald-500 text-[9px] font-bold text-white border-2 border-background">
              ✓
            </span>
          </>
        )}

        {/* Floating tooltip badge on hover */}
        {!isOpen && (
          <span className="pointer-events-none absolute right-16 whitespace-nowrap rounded-xl bg-foreground/90 px-3 py-1.5 text-xs font-semibold text-background shadow-lg backdrop-blur-md opacity-0 group-hover:opacity-100 transition-opacity">
            Trợ lý Viva AI · Nhấp để hỏi đáp
          </span>
        )}
      </button>
    </div>
  );
}

