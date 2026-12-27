import { useMemo, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { Link, useSearchParams } from "react-router-dom";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { ArrowLeft, ArrowRight, BookOpen, CheckCircle2, ChevronRight, Circle, HelpCircle, Lightbulb, Loader2, Search, Sparkles, Award } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { apiFetch, fetchExercises, fetchLesson, fetchLessons, fetchQuiz, submitQuiz } from "@/services/apiService";
import { EmptyState, PageError, PageLoading } from "@/components/PageStates";

// Quiz chỉ mở sau khi sinh viên đã đọc xong bài (đánh dấu đã đọc) và chủ động bấm "Làm bài kiểm tra".
function QuizGate({ lessonId, lessonRead }: { lessonId: string; lessonRead: boolean }) {
  const [open, setOpen] = useState(false);
  if (open && lessonRead) return <QuizPanel lessonId={lessonId} />;
  return (
    <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-dashed border-primary/30 bg-primary/5 p-5">
      <div className="flex items-start gap-3">
        <HelpCircle className="mt-0.5 h-5 w-5 shrink-0 text-primary" />
        <div>
          <p className="text-xs font-bold text-foreground">Bài kiểm tra cuối bài</p>
          <p className="mt-0.5 text-xs text-muted-foreground">
            {lessonRead
              ? "Bạn đã đọc xong bài học. Sẵn sàng kiểm tra mức độ hiểu bài?"
              : "Hãy đọc hết bài học và bấm \"Đánh dấu đã đọc\" để mở bài kiểm tra."}
          </p>
        </div>
      </div>
      <Button size="sm" disabled={!lessonRead} onClick={() => setOpen(true)} className="rounded-xl text-xs font-semibold">
        Làm bài kiểm tra
        <ArrowRight className="ml-1.5 h-3.5 w-3.5" />
      </Button>
    </div>
  );
}

function QuizPanel({ lessonId }: { lessonId: string }) {
  const client = useQueryClient();
  const query = useQuery({ queryKey: ["quiz", lessonId], queryFn: () => fetchQuiz(lessonId) });
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const mutation = useMutation({
    mutationFn: () => submitQuiz(lessonId, (query.data?.questions ?? []).map((_, index) => answers[index] ?? -1)),
    onSuccess: () => {
      void client.invalidateQueries({ queryKey: ["progress"] });
      void client.invalidateQueries({ queryKey: ["learning-path"] });
    },
  });

  const questions = query.data?.questions ?? [];
  const answerCount = Object.keys(answers).length;
  const reset = () => { mutation.reset(); setAnswers({}); };

  if (query.isPending) return (
    <section className="surface-card mt-8 p-6">
      <PageLoading label="Đang tải câu hỏi ôn tập..." />
    </section>
  );

  if (query.isError) {
    return (query.error as Error & { status?: number }).status === 404 ? (
      <p className="mt-8 text-xs text-muted-foreground">Bài học này chưa có câu hỏi ôn tập.</p>
    ) : (
      <section className="mt-8">
        <PageError retry={() => { void query.refetch(); }} message="Chưa tải được câu hỏi ôn tập của bài học này." />
      </section>
    );
  }

  if (!questions.length) return null;

  return (
    <section className="surface-card mt-10 overflow-hidden border-border/80 shadow-md">
      <div className="flex items-center gap-3 border-b border-border/80 bg-muted/30 p-5">
        <span className="flex h-9 w-9 items-center justify-center rounded-xl bg-primary/10 text-primary">
          <HelpCircle className="h-5 w-5" />
        </span>
        <div>
          <h2 className="text-sm font-bold text-foreground">Kiểm tra nhanh</h2>
          <p className="mt-0.5 text-xs text-muted-foreground">Một vài câu hỏi trắc nghiệm để chắc rằng bạn đã nắm vững kiến thức.</p>
        </div>
        <span className="ml-auto rounded-full bg-primary/10 px-2.5 py-1 font-mono text-[11px] font-bold text-primary">
          {questions.length} câu
        </span>
      </div>

      <div className="space-y-6 p-5 sm:p-7">
        {questions.map((q, qi) => {
          const feedback = mutation.data?.results?.find(r => r.question_id === q.id);
          return (
            <fieldset key={q.id} className="space-y-3 rounded-2xl border border-border/70 p-4 bg-card/60 shadow-xs" disabled={mutation.isPending || mutation.isSuccess}>
              <legend className="mb-2 text-xs font-bold leading-6 text-foreground">
                <span className="mr-2 inline-flex h-5 w-5 items-center justify-center rounded-full bg-primary/10 text-primary font-mono text-[11px]">
                  {qi + 1}
                </span>
                <span className="flex-1 whitespace-pre-wrap">{q.question}</span>
              </legend>

              <div className="grid gap-2.5 sm:grid-cols-2 pt-1">
                {q.options.map((option, oi) => {
                  const selected = answers[qi] === oi;
                  const correct = feedback && feedback.correct_answer === oi;
                  return (
                    <label
                      key={oi}
                      className={`flex cursor-pointer items-start gap-3 rounded-xl border p-3.5 text-xs leading-relaxed transition-all ${
                        correct
                          ? "border-emerald-500 bg-emerald-500/10 text-emerald-900 dark:text-emerald-200 font-semibold shadow-xs"
                          : feedback && selected && !feedback.correct
                          ? "border-destructive bg-destructive/10 text-destructive font-medium shadow-xs"
                          : selected
                          ? "border-primary bg-primary/10 text-primary font-semibold shadow-xs"
                          : "border-border/80 hover:border-primary/40 hover:bg-muted/30"
                      }`}
                    >
                      <input
                        type="radio"
                        className="mt-0.5 h-4 w-4 shrink-0 accent-primary"
                        name={"question-" + q.id}
                        checked={selected}
                        onChange={() => setAnswers(a => ({ ...a, [qi]: oi }))}
                      />
                      <span className="flex-1 whitespace-pre-wrap">{option}</span>
                      {correct && <CheckCircle2 className="ml-auto mt-0.5 h-4 w-4 shrink-0 text-emerald-500" />}
                    </label>
                  );
                })}
              </div>

              {feedback?.explanation && (
                <div className="mt-2 rounded-xl bg-muted/40 p-3 text-xs leading-relaxed text-muted-foreground border border-border/60">
                  <span className="font-semibold text-foreground">Giải thích: </span>
                  {feedback.explanation}
                </div>
              )}
            </fieldset>
          );
        })}

        {mutation.isError && (
          <p role="alert" className="text-xs text-destructive rounded-lg bg-destructive/10 p-3">
            Chưa chấm được câu trả lời. Hãy kiểm tra kết nối và thử lại.
          </p>
        )}

        {mutation.isSuccess ? (
          <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-primary/20 bg-gradient-hero p-5 shadow-xs">
            <div className="flex items-center gap-3.5">
              <span className="flex h-11 w-11 items-center justify-center rounded-2xl bg-primary text-white shadow-sm">
                <Award size={22} />
              </span>
              <div>
                <p className="text-sm font-bold text-foreground">
                  Bạn trả lời đúng {mutation.data.correct}/{mutation.data.total} câu.
                </p>
                <p className="mt-0.5 text-xs font-semibold text-primary font-mono">
                  Điểm ôn tập: {mutation.data.score}/100
                </p>
              </div>
            </div>
            <Button variant="outline" size="sm" onClick={reset} className="rounded-xl font-semibold">
              Làm lại bài kiểm tra
            </Button>
          </div>
        ) : (
          <div className="flex flex-wrap items-center justify-between gap-3 border-t border-border/80 pt-4">
            <p className="text-xs font-medium text-muted-foreground">
              Đã chọn <span className="font-bold text-foreground">{answerCount}</span>/{questions.length} câu trả lời
            </p>
            <Button
              size="sm"
              onClick={() => mutation.mutate()}
              disabled={answerCount !== questions.length || mutation.isPending}
              className="rounded-xl font-bold shadow-sm"
            >
              {mutation.isPending ? <Loader2 className="mr-2 h-4 w-4 animate-spin" /> : <CheckCircle2 className="mr-2 h-4 w-4" />}
              Kiểm tra đáp án
            </Button>
          </div>
        )}
      </div>
    </section>
  );
}

export default function Documents() {
  const [params, setParams] = useSearchParams();
  const [search, setSearch] = useState("");
  const [showContents, setShowContents] = useState(false);
  const client = useQueryClient();
  const list = useQuery({ queryKey: ["lessons"], queryFn: fetchLessons });
  const exercises = useQuery({ queryKey: ["exercises"], queryFn: () => fetchExercises() });
  const lessons = useMemo(() => list.data ?? [], [list.data]);
  const selectedId = params.get("lesson") || lessons[0]?.id;
  const selected = lessons.find(lesson => lesson.id === selectedId);
  const detail = useQuery({ queryKey: ["lesson", selectedId], queryFn: () => fetchLesson(selectedId!), enabled: Boolean(selectedId) });

  const completion = useMutation({
    mutationFn: (id: string) => apiFetch<{ lesson_id: string; completed: boolean }>("/api/lessons/" + encodeURIComponent(id) + "/complete", { method: "POST" }),
    onSuccess: (_result, id) => {
      void client.invalidateQueries({ queryKey: ["lesson", id] });
      void client.invalidateQueries({ queryKey: ["lessons"] });
      void client.invalidateQueries({ queryKey: ["progress"] });
      void client.invalidateQueries({ queryKey: ["learning-path"] });
    },
  });

  const chapters = useMemo(() => {
    const grouped = new Map<string, typeof lessons>();
    lessons
      .filter(lesson => !search || (lesson.title + " " + lesson.chapter).toLocaleLowerCase("vi").includes(search.toLocaleLowerCase("vi")))
      .forEach(lesson => grouped.set(lesson.chapter, [...(grouped.get(lesson.chapter) ?? []), lesson]));
    return [...grouped.entries()];
  }, [lessons, search]);

  const index = lessons.findIndex(lesson => lesson.id === selectedId);
  const related = (exercises.data ?? []).filter(exercise => detail.data?.exercise_ids?.includes(exercise.id));
  const navigateLesson = (id: string) => {
    setParams({ lesson: id });
    setShowContents(false);
    completion.reset();
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <div className="flex min-h-[calc(100dvh-4rem)] flex-col lg:flex-row">
      {/* Sidebar Navigation */}
      <aside className="shrink-0 border-b border-border/80 bg-card lg:sticky lg:top-16 lg:h-[calc(100dvh-4rem)] lg:w-[280px] lg:self-start lg:overflow-y-auto lg:border-b-0 lg:border-r">
        <div className="p-5 lg:pb-4 space-y-3">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <BookOpen className="h-4 w-4 text-primary" />
              <h2 className="text-sm font-bold text-foreground">Thư viện Python</h2>
            </div>
            <Button variant="ghost" size="sm" onClick={() => setShowContents(v => !v)} className="h-7 text-xs lg:hidden">
              {showContents ? "Đóng" : "Mục lục"}
              <ChevronRight className={"ml-1 h-3 w-3 transition-transform " + (showContents ? "rotate-90" : "")} />
            </Button>
          </div>

          <div className="relative">
            <Search className="absolute left-3 top-2.5 h-3.5 w-3.5 text-muted-foreground" />
            <Input
              aria-label="Tìm bài học"
              placeholder="Tìm kiếm bài học..."
              className="h-8.5 pl-8 text-xs rounded-xl"
              value={search}
              onFocus={() => setShowContents(true)}
              onChange={e => setSearch(e.target.value)}
            />
          </div>
          <p className="hidden text-[11px] text-muted-foreground lg:block">
            {lessons.length} bài học · Lý thuyết có ví dụ và kiểm tra nhanh
          </p>
        </div>

        <nav aria-label="Mục lục bài học" className={(showContents ? "block " : "hidden ") + "space-y-6 px-3 pb-6 lg:block"}>
          {list.isPending ? (
            <PageLoading label="Đang tải danh mục…" />
          ) : chapters.map(([chapter, items]) => (
            <div key={chapter} className="space-y-1">
              <h3 className="mb-2 px-2 text-[10px] font-bold uppercase tracking-wider text-muted-foreground">
                {chapter}
              </h3>
              <div className="space-y-0.5">
                {items.map(lesson => (
                  <button
                    key={lesson.id}
                    aria-current={lesson.id === selectedId ? "page" : undefined}
                    onClick={() => navigateLesson(lesson.id)}
                    className={`flex w-full items-start gap-2.5 rounded-xl px-2.5 py-2 text-left text-xs leading-relaxed transition-all ${
                      lesson.id === selectedId
                        ? "bg-primary/10 font-bold text-primary shadow-xs"
                        : "text-muted-foreground hover:bg-muted/50 hover:text-foreground"
                    }`}
                  >
                    {lesson.completed ? (
                      <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0 text-emerald-500" />
                    ) : (
                      <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-current opacity-60" />
                    )}
                    <span className="flex-1 truncate">{lesson.title}</span>
                  </button>
                ))}
              </div>
            </div>
          ))}
          {!list.isPending && !list.isError && !chapters.length && (
            <p className="px-3 text-xs text-muted-foreground">Không tìm thấy bài học phù hợp.</p>
          )}
        </nav>
      </aside>

      {/* Main Content Article */}
      <div className="min-w-0 flex-1 bg-background">
        {list.isPending ? (
          <PageLoading label="Đang tải nội dung bài học..." />
        ) : list.isError ? (
          <div className="p-8"><PageError retry={() => { void list.refetch(); }} /></div>
        ) : !lessons.length ? (
          <div className="p-8"><EmptyState title="Thư viện đang trống" description="Bài học sẽ xuất hiện khi máy chủ có học liệu." /></div>
        ) : (
          <article className="mx-auto max-w-[880px] p-6 sm:p-10 xl:px-14 space-y-6">
            <div className="flex flex-wrap items-center gap-2 text-xs text-muted-foreground">
              <BookOpen className="h-3.5 w-3.5 text-primary" />
              <span>Kiến thức Python</span>
              <ChevronRight className="h-3 w-3" />
              <span className="font-medium text-foreground">{selected?.chapter || "Bài học"}</span>
            </div>

            {detail.isPending ? (
              <PageLoading label="Đang tải chi tiết bài học..." />
            ) : detail.isError ? (
              <PageError retry={() => { void detail.refetch(); }} message="Không tìm thấy nội dung bài học." />
            ) : detail.data && (
              <>
                <div>
                  <span className="mb-2 inline-flex rounded-lg border border-primary/20 bg-primary/10 px-2.5 py-0.5 text-[10px] font-bold uppercase tracking-wider text-primary">
                    Bài học Python
                  </span>
                  <h1 className="text-2xl font-extrabold leading-tight tracking-tight sm:text-3xl text-foreground mt-1">
                    {detail.data.title}
                  </h1>
                </div>

                {detail.data.summary && (
                  <div className="rounded-2xl border border-primary/20 bg-gradient-hero p-5 shadow-xs">
                    <div className="mb-2 flex items-center gap-2 text-xs font-bold text-primary">
                      <Lightbulb className="h-4 w-4" />
                      <span>Tóm tắt bài học</span>
                    </div>
                    <p className="text-xs leading-relaxed text-foreground/90">{detail.data.summary}</p>
                  </div>
                )}

                {detail.data.content ? (
                  <div className="markdown-body">
                    <ReactMarkdown remarkPlugins={[remarkGfm]}>{detail.data.content}</ReactMarkdown>
                  </div>
                ) : (
                  <EmptyState title="Bài học chưa có nội dung" />
                )}

                {/* Mark as Completed */}
                <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-border/80 bg-card p-5 shadow-sm">
                  <div>
                    <p className="text-xs font-bold text-foreground">
                      {detail.data.completed ? "Bạn đã đọc xong bài học này." : "Đã nắm vững nội dung bài học?"}
                    </p>
                    <p className="mt-0.5 text-xs text-muted-foreground">
                      Đánh dấu đã đọc để ghi nhận điểm chuyên cần và cập nhật lộ trình.
                    </p>
                  </div>
                  <Button
                    variant={detail.data.completed ? "outline" : "default"}
                    size="sm"
                    disabled={detail.data.completed || completion.isPending}
                    onClick={() => completion.mutate(detail.data.id)}
                    className="rounded-xl text-xs font-semibold"
                  >
                    {completion.isPending ? (
                      <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                    ) : (
                      <CheckCircle2 className="mr-2 h-4 w-4" />
                    )}
                    {detail.data.completed ? "Đã đọc" : "Đánh dấu đã đọc"}
                  </Button>
                </div>

                {completion.isError && (
                  <p role="alert" className="text-xs text-destructive">Chưa lưu được tiến độ. Vui lòng bấm thử lại.</p>
                )}

                {/* Interactive Quiz Panel */}
                <QuizGate lessonId={detail.data.id} lessonRead={Boolean(detail.data.completed)} key={detail.data.id} />

                {/* Lesson Navigation Buttons */}
                <div className="flex items-center justify-between gap-4 border-t border-border/80 pt-6">
                  {index > 0 ? (
                    <Button variant="ghost" size="sm" onClick={() => navigateLesson(lessons[index-1].id)} className="rounded-xl text-xs font-semibold max-w-[48%]">
                      <ArrowLeft className="mr-2 h-3.5 w-3.5 shrink-0" />
                      <span className="truncate">{lessons[index-1].title}</span>
                    </Button>
                  ) : <span />}

                  {index >= 0 && index < lessons.length - 1 && (
                    <Button variant="outline" size="sm" onClick={() => navigateLesson(lessons[index+1].id)} className="rounded-xl text-xs font-semibold max-w-[48%] ml-auto">
                      <span className="truncate">{lessons[index+1].title}</span>
                      <ArrowRight className="ml-2 h-3.5 w-3.5 shrink-0" />
                    </Button>
                  )}
                </div>

                {/* Related Practice Labs */}
                <div className="rounded-2xl border border-primary/20 bg-gradient-hero p-5 shadow-xs">
                  <div className="flex items-start gap-3">
                    <Sparkles className="mt-0.5 h-5 w-5 shrink-0 text-primary" />
                    <div>
                      <p className="text-xs font-bold text-foreground">Thực hành ngay với bài tập liên quan</p>
                      <p className="mt-1 text-xs text-muted-foreground">Áp dụng kiến thức vừa học vào phòng thực hành Lab để nhớ lâu hơn.</p>
                    </div>
                  </div>
                  <div className="mt-4 flex flex-wrap gap-2">
                    {related.length ? related.map(exercise => (
                      <Button key={exercise.id} asChild size="sm" variant="outline" className="rounded-xl h-auto py-2 text-xs font-semibold bg-card/80">
                        <Link to={"/lab?exercise=" + exercise.id}>
                          {exercise.title}
                          <ArrowRight className="ml-2 h-3 w-3 shrink-0" />
                        </Link>
                      </Button>
                    )) : (
                      <Button asChild size="sm" className="rounded-xl text-xs font-semibold">
                        <Link to="/exercises">
                          Mở kho bài tập thực hành
                          <ArrowRight className="ml-2 h-3.5 w-3.5" />
                        </Link>
                      </Button>
                    )}
                  </div>
                </div>
              </>
            )}
          </article>
        )}
      </div>
    </div>
  );
}
