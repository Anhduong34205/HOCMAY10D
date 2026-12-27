import { useQuery } from "@tanstack/react-query";
import { ArrowRight, BookOpen, Clock3, Code2, Download, Flame, GraduationCap, Sparkles, Trophy, Award, CheckCircle2, FileSpreadsheet, ShieldCheck } from "lucide-react";
import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { fetchExercises, fetchProgress, getProgressExportUrl } from "@/services/apiService";
import { DifficultyBadge, EmptyState, PageError, PageLoading } from "@/components/PageStates";

export default function Profile() {
  const query = useQuery({ queryKey: ["progress"], queryFn: fetchProgress });
  const exercises = useQuery({ queryKey: ["exercises"], queryFn: () => fetchExercises() });

  if (query.isPending) return (
    <div className="page-shell"><PageLoading label="Đang tải hồ sơ học tập..." /></div>
  );

  if (query.isError || !query.data) return (
    <div className="page-shell"><PageError retry={() => { void query.refetch(); }} /></div>
  );

  const profile = query.data.profile;
  const scored = (exercises.data ?? []).filter(ex => typeof ex.best_score === "number");
  const averageScore = scored.length ? Math.round(scored.reduce((total, ex) => total + ex.best_score, 0) / scored.length) : "—";

  const formatDate = (date?: string) => {
    if (!date) return "Đã hoàn thành";
    const parsed = new Date(date);
    return Number.isNaN(parsed.getTime()) ? date : parsed.toLocaleDateString("vi-VN", { timeZone: "Asia/Saigon" });
  };

  return (
    <div className="page-shell animate-fade-in">
      {/* Page Header with Export CTA */}
      <div className="flex flex-wrap items-center justify-between gap-5">
        <div>
          <div className="page-eyebrow">
            <GraduationCap className="h-3.5 w-3.5" />
            <span>Dữ liệu thực nghiệm & Báo cáo đề tài</span>
          </div>
          <h1 className="page-title text-foreground">Hành trình của tôi</h1>
          <p className="page-description">
            Theo dõi sự tiến bộ, kết quả nộp bài thực tế và trích xuất số liệu phục vụ đánh giá đề tài nghiên cứu khoa học.
          </p>
        </div>

        <Button asChild variant="outline" size="sm" className="rounded-xl font-bold shadow-xs border-primary/30 text-primary hover:bg-primary/5">
          <a href={getProgressExportUrl()} download>
            <Download className="mr-2 h-4 w-4" />
            Tải báo cáo CSV
          </a>
        </Button>
      </div>

      {/* Student Profile Card */}
      <section className="surface-card p-6 sm:p-8 relative overflow-hidden bg-gradient-hero border-border/80 shadow-md">
        <div className="flex flex-wrap items-center gap-6">
          <div className="flex h-20 w-20 shrink-0 items-center justify-center rounded-3xl border-2 border-primary/25 bg-primary text-white shadow-md">
            <GraduationCap className="h-10 w-10" />
          </div>

          <div className="flex-1 min-w-[240px]">
            <div className="flex flex-wrap items-center gap-3">
              <h2 className="text-2xl font-extrabold tracking-tight text-foreground">{profile.name}</h2>
              <span className="rounded-full border border-primary/25 bg-card/80 px-3 py-0.5 text-xs font-bold text-primary shadow-xs">
                {typeof profile.level === "number" ? "Cấp độ " + profile.level : profile.level}
              </span>
            </div>

            <p className="mt-1 text-xs text-muted-foreground font-medium">
              {profile.department} · Mã đề tài: NCKH-SV-2026
            </p>

            <div className="mt-4 flex flex-wrap items-center gap-3">
              <div className="inline-flex items-center gap-2 rounded-xl bg-card/90 px-3 py-1.5 border border-border/80 shadow-xs">
                <Sparkles className="h-3.5 w-3.5 text-primary" />
                <span className="text-xs font-bold font-mono text-primary">{profile.xp} XP</span>
                <span className="text-[10px] text-muted-foreground">Điểm kinh nghiệm</span>
              </div>

              <div className="inline-flex items-center gap-2 rounded-xl bg-card/90 px-3 py-1.5 border border-border/80 shadow-xs">
                <ShieldCheck className="h-3.5 w-3.5 text-emerald-500" />
                <span className="text-xs font-semibold text-foreground">Xác thực hệ thống: Hoạt động</span>
              </div>
            </div>
          </div>

          <div className="rounded-2xl border border-border/80 bg-card/80 p-4 text-xs max-w-xs space-y-1.5 shadow-xs">
            <p className="font-bold text-foreground flex items-center gap-1.5">
              <FileSpreadsheet className="h-4 w-4 text-primary" /> Xuất dữ liệu nghiên cứu
            </p>
            <p className="text-[11px] text-muted-foreground leading-relaxed">
              Dữ liệu log các lần chạy, nộp bài và thời gian giải được tổng hợp đầy đủ theo định dạng CSV chuẩn.
            </p>
          </div>
        </div>
      </section>

      {/* 4 Stat Cards */}
      <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
        {[
          { label: "Bài hoàn thành", value: profile.stats.exercises_completed, unit: "bài tập", icon: Trophy, color: "text-emerald-500" },
          { label: "Điểm trung bình", value: averageScore, unit: "/ 100 điểm", icon: Award, color: "text-primary" },
          { label: "Bài học đã đọc", value: profile.stats.documents_read, unit: "bài học", icon: BookOpen, color: "text-cyan-500" },
          { label: "Bài đang làm", value: exercises.isSuccess ? exercises.data.filter(ex => ex.status === "in_progress").length : "—", unit: "bài tập", icon: Code2, color: "text-amber-500" },
        ].map(s => (
          <div className="surface-card surface-card-hover p-5" key={s.label}>
            <div className="mb-4 flex items-center justify-between">
              <p className="text-xs font-semibold text-muted-foreground">{s.label}</p>
              <s.icon className={`h-5 w-5 ${s.color}`} />
            </div>
            <p className="text-3xl font-extrabold tracking-tight font-mono text-foreground">
              {s.value}
              <span className="ml-1.5 text-xs font-normal text-muted-foreground">{s.unit}</span>
            </p>
          </div>
        ))}
      </div>

      {/* Skills Matrix & Completed Exercises Showcase */}
      <div className="grid items-start gap-6 xl:grid-cols-2">
        {/* Python Skills Progress */}
        <section className="surface-card p-6 sm:p-7 shadow-sm">
          <div className="mb-6 flex items-center justify-between border-b border-border/70 pb-4">
            <div className="flex items-center gap-2.5">
              <Code2 className="h-5 w-5 text-primary" />
              <h2 className="section-title text-base">Kỹ năng Python</h2>
            </div>
            <span className="text-xs font-medium text-muted-foreground">Tự động đánh giá theo chủ đề</span>
          </div>

          {profile.skills.length ? (
            <div className="space-y-5">
              {profile.skills.map(s => (
                <div key={s.name} className="space-y-1.5">
                  <div className="flex items-center justify-between text-xs">
                    <span className="font-semibold text-foreground">{s.name}</span>
                    <span className="font-mono text-xs font-bold text-primary">{Math.round(s.progress)}%</span>
                  </div>
                  <Progress className="h-2 rounded-full" value={s.progress} />
                </div>
              ))}
            </div>
          ) : (
            <EmptyState title="Chưa có dữ liệu kỹ năng" description="Hãy nộp bài tập đầu tiên để hệ thống bắt đầu phân tích năng lực." />
          )}
        </section>

        {/* Completed Exercises Showcase */}
        <section className="surface-card overflow-hidden shadow-sm">
          <div className="flex items-center justify-between border-b border-border/70 p-5 bg-muted/20">
            <div className="flex items-center gap-2.5">
              <Trophy className="h-5 w-5 text-emerald-500" />
              <h2 className="section-title text-base">Bài đã hoàn thành</h2>
            </div>
            <span className="rounded-full bg-emerald-500/10 px-2.5 py-0.5 text-xs font-bold text-emerald-600 dark:text-emerald-400 font-mono">
              {profile.completed_exercises.length} bài đạt 100đ
            </span>
          </div>

          {profile.completed_exercises.length ? (
            <div className="divide-y divide-border/70 max-h-[380px] overflow-y-auto">
              {profile.completed_exercises.map((ex, i) => (
                <div key={ex.id ?? i} className="flex items-center gap-4 p-4 hover:bg-muted/30 transition-colors">
                  <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 font-bold text-xs">
                    <CheckCircle2 size={16} />
                  </span>

                  <div className="min-w-0 flex-1">
                    {ex.id ? (
                      <Link to={"/lab?exercise=" + ex.id} className="text-xs font-bold text-foreground hover:text-primary transition-colors truncate block">
                        {ex.title}
                      </Link>
                    ) : (
                      <p className="text-xs font-bold text-foreground truncate">{ex.title}</p>
                    )}
                    <p className="mt-0.5 text-[10px] text-muted-foreground">{formatDate(ex.completed_date)}</p>
                  </div>

                  <DifficultyBadge difficulty={ex.difficulty} />

                  <span className="font-mono text-xs font-bold text-emerald-600 dark:text-emerald-400">
                    {ex.best_score ?? 100}đ
                  </span>
                </div>
              ))}
            </div>
          ) : (
            <div className="p-8 text-center space-y-3">
              <EmptyState title="Bắt đầu với bài tập đầu tiên" description="Những bài nộp đạt 100 điểm sẽ tự động được ghi nhận tại đây." />
              <Button size="sm" className="rounded-xl text-xs font-bold" asChild>
                <Link to="/exercises">
                  Mở kho bài tập
                  <ArrowRight className="ml-2 h-3.5 w-3.5" />
                </Link>
              </Button>
            </div>
          )}
        </section>
      </div>

      {/* Weaknesses and AI Suggestions */}
      <section className="rounded-2xl border border-primary/20 bg-gradient-hero p-6 shadow-sm">
        <div className="mb-4 flex items-center gap-2">
          <Sparkles className="h-5 w-5 text-primary" />
          <h2 className="section-title text-base">Gợi ý củng cố kiến thức từ Viva AI</h2>
        </div>
        {profile.weaknesses.length ? (
          <div className="grid gap-4 md:grid-cols-3">
            {profile.weaknesses.map(w => (
              <div key={w.topic} className="rounded-xl border border-border/80 bg-card p-4 space-y-2 shadow-xs">
                <h3 className="text-xs font-bold text-primary">{w.topic}</h3>
                <p className="text-xs leading-relaxed text-muted-foreground">{w.detail}</p>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-xs leading-relaxed text-muted-foreground">
            Dữ liệu kỹ năng đang tiến triển tốt. Tiếp tục giải các bài tập Trung bình và Khó để nhận các phân tích chuyên sâu hơn.
          </p>
        )}
      </section>
    </div>
  );
}
