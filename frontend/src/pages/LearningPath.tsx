import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { ArrowRight, BookOpen, Check, CheckCircle2, ChevronDown, ChevronRight, Code2, LockKeyhole, Route, Sparkles, Trophy } from "lucide-react";
import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { fetchLearningPath, fetchLessons, type LearningPathChapter } from "@/services/apiService";
import { DifficultyBadge, EmptyState, PageError, PageLoading } from "@/components/PageStates";

export default function LearningPath() {
  const query = useQuery({ queryKey: ["learning-path"], queryFn: fetchLearningPath });
  const [expanded, setExpanded] = useState<string | null>(null);
  const path = query.data?.path ?? [];
  const goals = path.flatMap(ch => ch.sub_goals);
  const completed = goals.filter(g => g.status === "completed").length;
  const overall = goals.length ? Math.round(completed / goals.length * 100) : 0;
  const firstIncomplete = path.find(ch => ch.progress < 100)?.id ?? path[0]?.id;
  const lessonsQuery = useQuery({ queryKey: ["lessons"], queryFn: fetchLessons });
  const allLessons = lessonsQuery.data ?? [];

  // Mỗi chương = các bài học lý thuyết (theo thứ tự); bài tập chỉ là phần vận dụng gắn dưới từng bài học.
  const lessonsOfChapter = (ch: LearningPathChapter) => {
    const ids = Array.from(new Set(ch.sub_goals.map(g => g.lesson_id).filter((id): id is string => Boolean(id))));
    const byChapter = allLessons.filter(l => l.chapter === ch.title).map(l => l.id);
    const order = Array.from(new Set([...byChapter, ...ids]));
    return order
      .map(id => {
        const info = allLessons.find(l => l.id === id);
        return {
          id,
          order: info?.order ?? 0,
          title: info?.title ?? id,
          summary: info?.summary ?? "",
          completed: Boolean(info?.completed),
          goals: ch.sub_goals.filter(g => g.lesson_id === id),
        };
      })
      .sort((a, b) => a.order - b.order);
  };

  return (
    <div className="page-shell animate-fade-in">
      {/* Header */}
      <div>
        <div className="page-eyebrow">
          <Route className="h-3.5 w-3.5" />
          <span>Lộ trình chinh phục lập trình Python</span>
        </div>
        <h1 className="page-title text-foreground">Hành Trình Từng Bước Đến Tự Tin Lập Trình</h1>
        <p className="page-description">
          Mỗi chương gồm các bài học lý thuyết theo thứ tự. Đọc hiểu bài học trước, sau đó làm các bài tập vận dụng đi kèm trong phòng Lab.
        </p>
      </div>

      {/* Progress Overview Hero Card */}
      <section className="surface-card p-6 sm:p-7 flex flex-col sm:flex-row items-center gap-6 bg-gradient-hero border-border/80 shadow-sm">
        <div className="stat-icon h-14 w-14 shrink-0 rounded-2xl bg-primary text-white shadow-md">
          <Route className="h-7 w-7" />
        </div>
        <div className="flex-1 w-full">
          <div className="mb-3 flex items-end justify-between">
            <div>
              <h2 className="text-sm font-bold text-foreground">Tiến độ lộ trình tổng thể</h2>
              <p className="mt-0.5 text-xs text-muted-foreground font-medium">
                {completed} / {goals.length} nội dung (bài học & bài tập) đã hoàn thành
              </p>
            </div>
            <span className="text-3xl font-extrabold tracking-tight font-mono text-primary">
              {overall}<span className="text-sm">%</span>
            </span>
          </div>
          <Progress value={overall} className="h-2.5 rounded-full" />
        </div>
      </section>

      {/* Chapters Accordion / Tree */}
      {query.isPending ? (
        <div className="p-8"><PageLoading label="Đang tải lộ trình học..." /></div>
      ) : query.isError ? (
        <div className="p-6"><PageError retry={() => { void query.refetch(); }} /></div>
      ) : !path.length ? (
        <EmptyState title="Chưa có dữ liệu lộ trình" description="Nội dung lộ trình sẽ được cập nhật từ máy chủ." />
      ) : (
        <div className="space-y-4">
          {path.map((ch, i) => {
            const open = expanded === null ? ch.id === firstIncomplete : expanded === ch.id;
            return (
              <section
                key={ch.id}
                className={`surface-card overflow-hidden transition-all duration-200 ${
                  open ? "border-primary/40 shadow-md ring-1 ring-primary/20" : "hover:border-primary/30"
                }`}
              >
                <button
                  onClick={() => setExpanded(open ? "" : ch.id)}
                  aria-expanded={open}
                  aria-controls={"chapter-" + ch.id}
                  className="flex w-full items-center gap-4 p-5 text-left transition-colors hover:bg-muted/30 sm:p-6"
                >
                  <span className={`flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl border font-mono text-sm font-bold shadow-xs ${
                    ch.progress === 100
                      ? "border-emerald-500/30 bg-emerald-500/10 text-emerald-600 dark:text-emerald-400"
                      : open
                      ? "border-primary/30 bg-primary/10 text-primary"
                      : "bg-muted/50 text-muted-foreground border-border/80"
                  }`}>
                    {ch.progress === 100 ? <Check className="h-6 w-6 stroke-[2.5]" /> : String(i + 1).padStart(2, "0")}
                  </span>

                  <div className="min-w-0 flex-1">
                    <h2 className="text-sm sm:text-base font-bold text-foreground">{ch.title}</h2>
                    <p className="mt-1 text-xs text-muted-foreground">
                      {lessonsOfChapter(ch).length} bài học lý thuyết · {ch.sub_goals.length} bài tập vận dụng · {ch.sub_goals.filter(g => g.status === "completed").length} đã đạt
                    </p>
                  </div>

                  <div className="hidden w-32 sm:block">
                    <div className="mb-1.5 text-right font-mono text-xs font-bold text-foreground">
                      {Math.round(ch.progress)}%
                    </div>
                    <Progress value={ch.progress} className="h-1.5 rounded-full" />
                  </div>

                  <ChevronDown className={`ml-2 h-4 w-4 shrink-0 text-muted-foreground transition-transform duration-200 ${open ? "rotate-180 text-primary" : ""}`} />
                </button>

                {open && (
                  <div id={"chapter-" + ch.id} className="space-y-2.5 border-t border-border/80 bg-muted/20 p-4 sm:p-5">
                    {lessonsOfChapter(ch).map((lesson, li) => (
                      <div key={lesson.id} className="rounded-xl border border-border/70 bg-card p-4 transition-all hover:border-primary/40 hover:shadow-xs">
                        <div className="flex flex-wrap items-center gap-3.5 sm:flex-nowrap">
                          <span className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-xl ${
                            lesson.completed
                              ? "bg-emerald-500/10 text-emerald-600 dark:text-emerald-400"
                              : "bg-primary/10 text-primary"
                          }`}>
                            {lesson.completed ? <CheckCircle2 className="h-5 w-5" /> : <BookOpen className="h-4 w-4" />}
                          </span>
                          <div className="min-w-0 flex-1">
                            <p className="text-[11px] font-semibold uppercase tracking-wide text-muted-foreground">Bài {li + 1} · Lý thuyết</p>
                            <h3 className="text-sm font-bold text-foreground">{lesson.title}</h3>
                            {lesson.summary && <p className="mt-0.5 text-xs text-muted-foreground leading-relaxed">{lesson.summary}</p>}
                          </div>
                          <Button size="sm" variant={lesson.completed ? "outline" : "default"} asChild className="ml-auto h-8 rounded-lg text-xs font-semibold px-3">
                            <Link to={"/documents?lesson=" + lesson.id}>
                              {lesson.completed ? "Ôn lại bài" : "Đọc bài học"}
                              <ChevronRight className="ml-1 h-3 w-3" />
                            </Link>
                          </Button>
                        </div>

                        {lesson.goals.length > 0 && (
                          <div className="mt-3 space-y-1.5 border-t border-dashed border-border/70 pt-3 sm:ml-12">
                            <p className="text-[11px] font-semibold text-muted-foreground">Bài tập vận dụng sau khi học xong</p>
                            {lesson.goals.map(g => (
                              <div key={g.id} className="flex items-center gap-2.5 rounded-lg px-2 py-1.5 hover:bg-muted/40">
                                {g.status === "completed" ? (
                                  <CheckCircle2 className="h-3.5 w-3.5 shrink-0 text-emerald-600 dark:text-emerald-400" />
                                ) : g.status === "locked" ? (
                                  <LockKeyhole className="h-3.5 w-3.5 shrink-0 text-muted-foreground" />
                                ) : (
                                  <Code2 className="h-3.5 w-3.5 shrink-0 text-muted-foreground" />
                                )}
                                <span className="min-w-0 flex-1 truncate text-xs text-foreground">{g.title}</span>
                                <DifficultyBadge difficulty={g.difficulty} />
                                {g.exercise_id && g.status !== "locked" && (
                                  <Link to={"/lab?exercise=" + g.exercise_id} className="shrink-0 text-xs font-semibold text-primary hover:underline">
                                    {g.status === "completed" ? "Làm lại" : "Luyện tập"}
                                  </Link>
                                )}
                              </div>
                            ))}
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                )}
              </section>
            );
          })}
        </div>
      )}

      {/* Footer Explore Card */}
      <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-dashed border-primary/30 bg-primary/5 p-6">
        <div>
          <h3 className="text-xs font-bold text-foreground">Bạn muốn chủ động thử thách?</h3>
          <p className="text-xs text-muted-foreground mt-0.5">Khám phá toàn bộ 70 bài tập được phân loại theo mức độ Dễ, Trung bình, Khó và Thử thách gỡ lỗi.</p>
        </div>
        <Button asChild size="sm" className="rounded-xl font-bold">
          <Link to="/exercises">
            Đến kho bài tập
            <ArrowRight className="ml-1.5 h-3.5 w-3.5" />
          </Link>
        </Button>
      </div>
    </div>
  );
}
