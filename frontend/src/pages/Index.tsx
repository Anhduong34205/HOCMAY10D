import { ArrowRight, BookOpen, CheckCheck, ChevronRight, Code2, Flame, Play, Route, Sparkles, Target, Trophy, Zap, Terminal, ShieldCheck } from "lucide-react";
import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { fetchExercises, fetchProgress } from "@/services/apiService";
import { DifficultyBadge, EmptyState, PageError, PageLoading } from "@/components/PageStates";

export default function Index() {
  const exercises = useQuery({ queryKey: ["exercises"], queryFn: () => fetchExercises() });
  const progress = useQuery({ queryKey: ["progress"], queryFn: fetchProgress });
  const profile = progress.data?.profile;
  const all = exercises.data ?? [];
  const completed = profile?.stats.exercises_completed ?? 0;
  const percent = all.length ? Math.min(100, Math.round(completed / all.length * 100)) : 0;
  
  const recommended = [...all].filter(ex => ex.status !== "completed").sort((a,b) => {
    const inProgress = Number(b.status === "in_progress") - Number(a.status === "in_progress");
    if (inProgress) return inProgress;
    return ({"Dễ":0,"Trung bình":1,"Khó":2}[a.difficulty] ?? 1) - ({"Dễ":0,"Trung bình":1,"Khó":2}[b.difficulty] ?? 1);
  }).slice(0, 3);

  const nextExercise = recommended[0] || all[0];

  return (
    <div className="page-shell animate-fade-in">
      {/* Top Banner & Eyebrow */}
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <div className="page-eyebrow">
            <Sparkles className="h-3.5 w-3.5" />
            <span>Không gian thực hành & Nghiên cứu khoa học</span>
          </div>
          <h1 className="page-title text-foreground">
            Luyện Lập Trình Python Với <span className="bg-gradient-to-r from-primary to-cyan-500 bg-clip-text text-transparent">Trợ Lý AI</span>
          </h1>
          <p className="page-description">
            Rèn luyện tư duy thuật toán từ mức độ Dễ đến Khó. Chạy code trong Sandbox cô lập, chấm điểm tức thì và đồng hành cùng gia sư AI sư phạm.
          </p>
        </div>
        <Link
          to="/learning-path"
          className="inline-flex items-center gap-2 rounded-xl border border-border/80 bg-card px-3.5 py-2 text-xs font-semibold text-foreground shadow-sm transition-all hover:border-primary/40 hover:text-primary"
        >
          <Route className="h-4 w-4 text-primary" />
          <span>Xem lộ trình Python</span>
          <ChevronRight className="h-3.5 w-3.5 text-muted-foreground" />
        </Link>
      </div>

      {/* Hero Interactive Showcase Card */}
      <section className="relative overflow-hidden rounded-3xl border border-border/90 bg-gradient-hero p-6 shadow-medium sm:p-8 lg:p-10">
        <div className="grid gap-8 lg:grid-cols-[1.25fr_1fr] lg:items-center">
          <div className="relative z-10 space-y-5">
            <div className="inline-flex items-center gap-2 rounded-full border border-primary/20 bg-card/80 px-3 py-1 text-xs font-semibold text-primary backdrop-blur shadow-sm">
              <Zap className="h-3.5 w-3.5 fill-current" />
              <span>Sẵn sàng cho sinh viên & người mới học</span>
            </div>
            
            <h2 className="text-3xl font-extrabold tracking-tight sm:text-4xl text-foreground leading-[1.2]">
              Tự tay viết code.<br />
              Chấm điểm tự động <span className="text-primary">100/100.</span>
            </h2>

            <p className="max-w-xl text-sm leading-relaxed text-muted-foreground sm:text-base">
              Không còn lo sợ báo lỗi cú pháp. VivaCode mang đến 70 bài tập chuẩn hóa 3 mức độ (kèm 8 bài thử thách gỡ lỗi), tự động chạy thử với dữ liệu stdin và giải thích tư duy từng bước.
            </p>

            <div className="flex flex-wrap items-center gap-3 pt-2">
              <Button asChild size="lg" className="rounded-xl shadow-md font-semibold text-sm h-11 px-6">
                <Link to={nextExercise ? `/lab?exercise=${nextExercise.id}` : "/lab"}>
                  <Play className="mr-2 h-4 w-4 fill-current" />
                  Tiếp tục thực hành
                  <ArrowRight className="ml-2 h-4 w-4" />
                </Link>
              </Button>

              <Button asChild variant="outline" size="lg" className="rounded-xl bg-card/80 backdrop-blur font-semibold text-sm h-11 px-5">
                <Link to="/exercises">
                  <Code2 className="mr-2 h-4 w-4 text-primary" />
                  Kho bài tập (70 bài)
                </Link>
              </Button>

              <Button asChild variant="ghost" size="lg" className="rounded-xl text-sm h-11 px-4 text-muted-foreground hover:text-foreground">
                <Link to="/documents">
                  <BookOpen className="mr-2 h-4 w-4" />
                  Thư viện lý thuyết
                </Link>
              </Button>
            </div>
          </div>

          {/* Interactive Code Preview Window */}
          <div className="relative hidden lg:block">
            <div className="relative mx-auto w-full max-w-[390px] rounded-2xl border border-border/80 bg-card shadow-large overflow-hidden transition-all duration-300 hover:shadow-2xl">
              <div className="flex items-center justify-between border-b border-border/80 bg-muted/50 px-4 py-3">
                <div className="flex gap-1.5">
                  <span className="h-2.5 w-2.5 rounded-full bg-rose-500/80" />
                  <span className="h-2.5 w-2.5 rounded-full bg-amber-500/80" />
                  <span className="h-2.5 w-2.5 rounded-full bg-emerald-500/80" />
                </div>
                <div className="flex items-center gap-1.5 text-xs font-mono font-medium text-muted-foreground">
                  <Terminal className="h-3.5 w-3.5" />
                  <span>solution.py</span>
                </div>
                <span className="rounded bg-primary/10 px-1.5 py-0.5 text-[9px] font-bold text-primary font-mono">Python 3.13</span>
              </div>

              <div className="p-5 font-mono text-xs leading-relaxed space-y-2 bg-code-bg">
                <div className="text-muted-foreground"># Nhập số nguyên N từ bàn phím</div>
                <div><span className="text-primary font-semibold">n</span> = <span className="text-amber-600 dark:text-amber-400">int</span>(<span className="text-amber-600 dark:text-amber-400">input</span>())</div>
                <div className="text-muted-foreground"># In dãy số từ 1 đến N</div>
                <div><span className="text-amber-600 dark:text-amber-400">print</span>(*<span className="text-amber-600 dark:text-amber-400">range</span>(<span className="text-emerald-600 dark:text-emerald-400">1</span>, n + <span className="text-emerald-600 dark:text-emerald-400">1</span>))</div>
              </div>

              <div className="border-t border-border/80 bg-emerald-500/10 px-5 py-3 flex items-center justify-between text-xs font-semibold text-emerald-600 dark:text-emerald-400">
                <div className="flex items-center gap-2">
                  <CheckCheck className="h-4 w-4" />
                  <span>Chấm điểm: 100/100 (Accepted)</span>
                </div>
                <span className="font-mono text-[11px] font-normal text-muted-foreground">⏱️ 32ms</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* 4 Key Metric Stat Cards */}
      {progress.isError && (
        <PageError retry={() => { void progress.refetch(); }} message="Chưa tải được tiến độ học tập. Hãy kiểm tra backend và thử lại." />
      )}
      
      <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
        {[
          {
            label: "Bài đã hoàn thành",
            value: profile ? completed : "—",
            total: all.length ? ` / ${all.length} bài` : "",
            icon: Trophy,
            color: "text-emerald-600 dark:text-emerald-400",
            bg: "bg-emerald-500/10",
            desc: "Đạt trọn vẹn 100 điểm",
          },
          {
            label: "Điểm tích lũy (XP)",
            value: profile ? profile.xp : "—",
            total: " XP",
            icon: Target,
            color: "text-primary",
            bg: "bg-primary/10",
            desc: "Dựa trên kết quả chấm điểm",
          },
          {
            label: "Bài học đã đọc",
            value: profile ? profile.stats.documents_read : "—",
            total: " bài học",
            icon: BookOpen,
            color: "text-cyan-600 dark:text-cyan-400",
            bg: "bg-cyan-500/10",
            desc: "Kiến thức nền tảng Python",
          },
          {
            label: "Môi trường thực thi",
            value: "Sandbox",
            total: " 100% OK",
            icon: ShieldCheck,
            color: "text-amber-600 dark:text-amber-400",
            bg: "bg-amber-500/10",
            desc: "Dual Runner Subprocess & Docker",
          },
        ].map((stat) => (
          <div key={stat.label} className="surface-card surface-card-hover p-5 flex flex-col justify-between">
            <div className="flex items-center justify-between">
              <span className={`flex h-11 w-11 items-center justify-center rounded-2xl ${stat.bg} ${stat.color} shadow-sm`}>
                <stat.icon className="h-5 w-5" />
              </span>
              <span className="text-[10px] font-semibold uppercase tracking-wider text-muted-foreground">
                Thực tế
              </span>
            </div>
            <div className="mt-4">
              <div className="flex items-baseline gap-1">
                <span className="text-2xl sm:text-3xl font-bold tracking-tight text-foreground">{stat.value}</span>
                <span className="text-xs font-medium text-muted-foreground">{stat.total}</span>
              </div>
              <p className="mt-1 text-xs font-semibold text-foreground">{stat.label}</p>
              <p className="mt-0.5 text-[11px] text-muted-foreground">{stat.desc}</p>
            </div>
          </div>
        ))}
      </div>

      {/* Main Content Grid: Recommended Exercises + Roadmap Widget */}
      <div className="grid gap-6 xl:grid-cols-[1.6fr_1fr]">
        {/* Recommended Exercises Section */}
        <section className="surface-card overflow-hidden">
          <div className="flex items-center justify-between border-b border-border/80 px-6 py-4 bg-muted/20">
            <div>
              <h2 className="section-title flex items-center gap-2">
                <Code2 className="h-4 w-4 text-primary" />
                <span>Bài tập đề xuất cho bạn</span>
              </h2>
              <p className="text-xs text-muted-foreground mt-0.5">Tiếp tục giải các bài tập phù hợp với cấp độ hiện tại</p>
            </div>
            <Link to="/exercises" className="inline-flex items-center gap-1 text-xs font-semibold text-primary hover:underline">
              Xem toàn bộ {all.length} bài
              <ChevronRight className="h-3.5 w-3.5" />
            </Link>
          </div>

          {exercises.isPending ? (
            <div className="p-8"><PageLoading /></div>
          ) : exercises.isError ? (
            <div className="p-6"><PageError retry={() => { void exercises.refetch(); }} /></div>
          ) : !recommended.length ? (
            <div className="p-8">
              <EmptyState
                title={all.length ? "Bạn đã giải xong toàn bộ bài tập!" : "Kho bài tập đang trống"}
                description={all.length ? "Hãy xem lại các bài tập khó để tối ưu thời gian thực thi." : "Bài tập sẽ hiển thị sau khi nạp dữ liệu."}
              />
            </div>
          ) : (
            <div className="divide-y divide-border/70">
              {recommended.map((ex, index) => (
                <Link
                  to={`/lab?exercise=${ex.id}`}
                  key={ex.id}
                  className="group flex items-center gap-4 px-6 py-4 transition-colors hover:bg-muted/40"
                >
                  <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-border/80 bg-muted/40 font-mono text-xs font-bold text-muted-foreground group-hover:border-primary/40 group-hover:text-primary transition-colors">
                    {String(index + 1).padStart(2, "0")}
                  </span>

                  <div className="min-w-0 flex-1">
                    <div className="flex items-center gap-2">
                      <p className="truncate text-sm font-semibold text-foreground group-hover:text-primary transition-colors">
                        {ex.title}
                      </p>
                      {ex.status === "in_progress" && (
                        <span className="rounded bg-amber-500/10 px-1.5 py-0.5 text-[9px] font-semibold text-amber-600 dark:text-amber-400">
                          Đang làm
                        </span>
                      )}
                    </div>
                    <p className="mt-1 line-clamp-1 text-xs text-muted-foreground">{ex.description}</p>
                    <div className="mt-2 flex items-center gap-2 text-[10px] text-muted-foreground">
                      <span className="font-medium text-foreground/80">{ex.topic}</span>
                      <span>·</span>
                      <span>Giới hạn: {ex.time_limit || 3}s</span>
                      <span>·</span>
                      <span>{ex.test_count || 8} tests</span>
                    </div>
                  </div>

                  <div className="shrink-0 flex items-center gap-3">
                    <DifficultyBadge difficulty={ex.difficulty} />
                    <Button size="sm" variant="outline" className="hidden sm:inline-flex rounded-lg text-xs h-8 px-3 font-medium group-hover:bg-primary group-hover:text-primary-foreground group-hover:border-primary transition-all">
                      Vào làm
                      <ArrowRight className="ml-1.5 h-3 w-3" />
                    </Button>
                  </div>
                </Link>
              ))}
            </div>
          )}
        </section>

        {/* Right Column: Roadmap Summary & AI Tutor Banner */}
        <div className="space-y-6">
          {/* Roadmap Card */}
          <section className="surface-card p-6">
            <div className="flex items-center justify-between mb-4">
              <div className="flex items-center gap-2">
                <Route className="h-4 w-4 text-primary" />
                <h2 className="section-title">Lộ trình Python</h2>
              </div>
              <span className="text-xs font-bold text-primary font-mono">{percent}% hoàn thành</span>
            </div>

            <Progress value={percent} className="h-2 rounded-full" />

            <div className="mt-4 space-y-2 text-xs text-muted-foreground leading-relaxed">
              <p>
                Lộ trình chuẩn từ kiến thức cơ bản (Nhập xuất, Cấu trúc rẽ nhánh, Vòng lặp) đến nâng cao (Mảng, Đệ quy, Thuật toán).
              </p>
            </div>

            <Button variant="outline" size="sm" className="mt-5 w-full rounded-xl text-xs font-semibold h-9" asChild>
              <Link to="/learning-path">
                Xem chi tiết lộ trình
                <ArrowRight className="ml-auto h-3.5 w-3.5" />
              </Link>
            </Button>
          </section>

          {/* AI Helper Banner */}
          <section className="relative overflow-hidden rounded-2xl border border-primary/20 bg-gradient-hero p-6 shadow-soft">
            <div className="flex items-start gap-3">
              <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-primary text-white shadow-md">
                <Sparkles className="h-5 w-5" />
              </div>
              <div>
                <h3 className="text-sm font-bold text-foreground">Trợ lý Viva AI Sư Phạm</h3>
                <p className="mt-1 text-xs leading-relaxed text-muted-foreground">
                  Gặp khó khăn khi viết code? Viva không giải bài hộ mà gợi ý hướng tư duy, phân tích lỗi `SyntaxError` hoặc `IndexError` ngay trong phòng Lab.
                </p>
                <Link
                  to="/lab"
                  className="mt-3 inline-flex items-center gap-1.5 text-xs font-bold text-primary hover:underline"
                >
                  Thử tương tác với Viva trong Lab
                  <ArrowRight className="h-3 w-3" />
                </Link>
              </div>
            </div>
          </section>
        </div>
      </div>

      <p className="pt-2 text-center text-xs text-muted-foreground/60">
        VivaCode · Đề tài Nghiên cứu Khoa học Sinh viên 2026 · Hệ thống học lập trình Python có Trợ lý AI
      </p>
    </div>
  );
}
