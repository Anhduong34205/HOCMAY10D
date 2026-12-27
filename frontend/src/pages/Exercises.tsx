import { useMemo, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { ArrowDownWideNarrow, ArrowRight, CheckCircle2, CircleDashed, Code2, ListFilter, ListChecks, Search, Trophy, X, Sparkles, Clock, Award } from "lucide-react";
import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Progress } from "@/components/ui/progress";
import { fetchExercises } from "@/services/apiService";
import { DifficultyBadge, EmptyState, PageError, PageLoading } from "@/components/PageStates";

const ranks: Record<string, number> = { "Dễ": 0, "Trung bình": 1, "Khó": 2 };

export default function Exercises() {
  const query = useQuery({ queryKey: ["exercises"], queryFn: () => fetchExercises() });
  const [search, setSearch] = useState("");
  const [difficulty, setDifficulty] = useState("all");
  const [topic, setTopic] = useState("all");
  const [status, setStatus] = useState("all");
  const [sort, setSort] = useState("difficulty");
  const [onlyDebugging, setOnlyDebugging] = useState(false);

  const exercises = useMemo(() => query.data ?? [], [query.data]);
  const topics = useMemo(() => [...new Set(exercises.map(ex => ex.topic))], [exercises]);
  const completed = exercises.filter(ex => ex.status === "completed").length;
  const hasFilter = Boolean(search || difficulty !== "all" || topic !== "all" || status !== "all" || onlyDebugging);

  const filtered = useMemo(() => exercises.filter(ex =>
    (!search || (ex.title + " " + ex.description + " " + ex.tags.join(" ")).toLocaleLowerCase("vi").includes(search.toLocaleLowerCase("vi"))) &&
    (difficulty === "all" || ex.difficulty === difficulty) &&
    (topic === "all" || ex.topic === topic) &&
    (status === "all" || (status === "not_started" ? !ex.status || ex.status === "not_started" : ex.status === status)) &&
    (!onlyDebugging || ex.tags.includes("debugging"))
  ).sort((a,b) =>
    sort === "name"
      ? a.title.localeCompare(b.title, "vi")
      : sort === "score"
      ? (b.best_score ?? 0) - (a.best_score ?? 0)
      : (ranks[a.difficulty] ?? 1) - (ranks[b.difficulty] ?? 1)
  ), [exercises, search, difficulty, topic, status, sort, onlyDebugging]);

  const clear = () => { setSearch(""); setDifficulty("all"); setTopic("all"); setStatus("all"); setOnlyDebugging(false); };

  const easyTotal = exercises.filter(ex => ex.difficulty === "Dễ").length;
  const medTotal = exercises.filter(ex => ex.difficulty === "Trung bình").length;
  const hardTotal = exercises.filter(ex => ex.difficulty === "Khó").length;

  const easyCompleted = exercises.filter(ex => ex.difficulty === "Dễ" && ex.status === "completed").length;
  const medCompleted = exercises.filter(ex => ex.difficulty === "Trung bình" && ex.status === "completed").length;
  const hardCompleted = exercises.filter(ex => ex.difficulty === "Khó" && ex.status === "completed").length;

  return (
    <div className="page-shell animate-fade-in">
      {/* Header */}
      <div className="flex flex-wrap items-end justify-between gap-5">
        <div>
          <div className="page-eyebrow">
            <Trophy className="h-3.5 w-3.5" />
            <span>Kho bài tập Python chuẩn hóa LeetCode Style</span>
          </div>
          <h1 className="page-title text-foreground">
            Luyện tập & Chinh phục Điểm số
          </h1>
          <p className="page-description">
            Toàn bộ {exercises.length || 50} bài tập chia thành 3 cấp độ (kèm 8 bài thử thách gỡ lỗi) với đầy đủ Input/Output chuẩn, giới hạn thời gian và bộ test cases tự động.
          </p>
        </div>
        <Button variant="outline" size="sm" asChild className="rounded-xl font-semibold">
          <Link to="/learning-path">
            <ListChecks className="mr-2 h-4 w-4 text-primary" />
            Xem lộ trình từng chương
          </Link>
        </Button>
      </div>

      {/* 4 Interactive Difficulty & Progress Cards */}
      <div className="grid gap-4 lg:grid-cols-[1.2fr_1fr_1fr_1fr]">
        {/* Total Overview Card */}
        <div
          onClick={() => { setDifficulty("all"); setOnlyDebugging(false); }}
          className={`surface-card surface-card-hover cursor-pointer p-5 flex flex-col justify-between ${
            difficulty === "all" && !onlyDebugging ? "ring-2 ring-primary/40 border-primary/40" : ""
          }`}
        >
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <span className="stat-icon"><Trophy className="h-5 w-5" /></span>
              <div>
                <h2 className="text-xs font-bold text-foreground">Tiến độ chung</h2>
                <p className="text-[11px] text-muted-foreground">{completed} / {exercises.length} bài đạt 100đ</p>
              </div>
            </div>
            <span className="text-xl font-mono font-bold text-primary">
              {exercises.length ? Math.round(completed / exercises.length * 100) : 0}%
            </span>
          </div>
          <div className="mt-4">
            <Progress className="h-2 rounded-full" value={exercises.length ? completed / exercises.length * 100 : 0} />
            <p className="mt-2 text-[10px] text-muted-foreground flex items-center justify-between">
              <span>Đạt khi vượt qua cả test công khai & ẩn</span>
              <span className="font-mono font-semibold text-foreground">{exercises.length || 50} bài</span>
            </p>
          </div>
        </div>

        {/* Level 1: Dễ (26 bài) */}
        <div
          onClick={() => setDifficulty(difficulty === "Dễ" ? "all" : "Dễ")}
          className={`surface-card surface-card-hover cursor-pointer p-5 flex flex-col justify-between border-emerald-500/25 bg-emerald-500/5 ${
            difficulty === "Dễ" ? "ring-2 ring-emerald-500/50 border-emerald-500/60" : ""
          }`}
        >
          <div className="flex items-center justify-between">
            <span className="inline-flex items-center gap-1.5 rounded-full bg-emerald-500/15 px-2.5 py-0.5 text-xs font-bold text-emerald-600 dark:text-emerald-400">
              <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" /> Cấp độ Dễ
            </span>
            <span className="font-mono text-xs font-semibold text-muted-foreground">{easyCompleted}/{easyTotal}</span>
          </div>
          <div className="mt-3">
            <p className="text-2xl font-extrabold font-mono text-emerald-600 dark:text-emerald-400">{easyTotal} <span className="text-xs font-normal text-muted-foreground">bài tập</span></p>
            <p className="text-[10px] text-muted-foreground mt-0.5">Nhập xuất, toán tử, rẽ nhánh if/else</p>
            <Progress className="h-1.5 mt-2.5 bg-emerald-500/20" value={easyTotal ? easyCompleted / easyTotal * 100 : 0} />
          </div>
        </div>

        {/* Level 2: Trung bình (16 bài) */}
        <div
          onClick={() => setDifficulty(difficulty === "Trung bình" ? "all" : "Trung bình")}
          className={`surface-card surface-card-hover cursor-pointer p-5 flex flex-col justify-between border-amber-500/25 bg-amber-500/5 ${
            difficulty === "Trung bình" ? "ring-2 ring-amber-500/50 border-amber-500/60" : ""
          }`}
        >
          <div className="flex items-center justify-between">
            <span className="inline-flex items-center gap-1.5 rounded-full bg-amber-500/15 px-2.5 py-0.5 text-xs font-bold text-amber-600 dark:text-amber-400">
              <span className="h-1.5 w-1.5 rounded-full bg-amber-500" /> Trung bình
            </span>
            <span className="font-mono text-xs font-semibold text-muted-foreground">{medCompleted}/{medTotal}</span>
          </div>
          <div className="mt-3">
            <p className="text-2xl font-extrabold font-mono text-amber-600 dark:text-amber-400">{medTotal} <span className="text-xs font-normal text-muted-foreground">bài tập</span></p>
            <p className="text-[10px] text-muted-foreground mt-0.5">Vòng lặp, mảng, chuỗi, hàm, đệ quy</p>
            <Progress className="h-1.5 mt-2.5 bg-amber-500/20" value={medTotal ? medCompleted / medTotal * 100 : 0} />
          </div>
        </div>

        {/* Level 3: Khó (8 bài) */}
        <div
          onClick={() => setDifficulty(difficulty === "Khó" ? "all" : "Khó")}
          className={`surface-card surface-card-hover cursor-pointer p-5 flex flex-col justify-between border-rose-500/25 bg-rose-500/5 ${
            difficulty === "Khó" ? "ring-2 ring-rose-500/50 border-rose-500/60" : ""
          }`}
        >
          <div className="flex items-center justify-between">
            <span className="inline-flex items-center gap-1.5 rounded-full bg-rose-500/15 px-2.5 py-0.5 text-xs font-bold text-rose-600 dark:text-rose-400">
              <span className="h-1.5 w-1.5 rounded-full bg-rose-500" /> Cấp độ Khó
            </span>
            <span className="font-mono text-xs font-semibold text-muted-foreground">{hardCompleted}/{hardTotal}</span>
          </div>
          <div className="mt-3">
            <p className="text-2xl font-extrabold font-mono text-rose-600 dark:text-rose-400">{hardTotal} <span className="text-xs font-normal text-muted-foreground">bài tập</span></p>
            <p className="text-[10px] text-muted-foreground mt-0.5">Quy hoạch động, tìm kiếm nhị phân, OOP</p>
            <Progress className="h-1.5 mt-2.5 bg-rose-500/20" value={hardTotal ? hardCompleted / hardTotal * 100 : 0} />
          </div>
        </div>
      </div>

      {/* Main Table Card */}
      <section className="surface-card overflow-hidden">
        {/* Controls Toolbar */}
        <div className="space-y-4 border-b border-border/80 p-5 bg-muted/20">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex flex-wrap items-center gap-2">
              {/* Filter Pill Buttons for E2E testing */}
              <div className="inline-flex rounded-xl bg-card border border-border/80 p-1 shadow-sm">
                {[
                  { v: "all", t: "Tất cả" },
                  { v: "Dễ", t: "Dễ" },
                  { v: "Trung bình", t: "Trung bình" },
                  { v: "Khó", t: "Khó" },
                ].map((d) => (
                  <button
                    key={d.v}
                    aria-pressed={difficulty === d.v}
                    onClick={() => setDifficulty(d.v)}
                    className={`rounded-lg px-3.5 py-1.5 text-xs font-semibold transition-all ${
                      difficulty === d.v
                        ? "bg-primary text-primary-foreground shadow-sm"
                        : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                    }`}
                  >
                    {d.t}
                  </button>
                ))}
              </div>

              {/* Debugging Challenges Toggle */}
              <button
                type="button"
                aria-pressed={onlyDebugging}
                onClick={() => setOnlyDebugging(!onlyDebugging)}
                className={`inline-flex items-center gap-1.5 rounded-xl border px-3 py-1.5 text-xs font-semibold transition-all shadow-sm ${
                  onlyDebugging
                    ? "border-amber-500 bg-amber-500/15 text-amber-600 dark:text-amber-400"
                    : "border-border/80 bg-card text-muted-foreground hover:text-foreground hover:bg-muted/50"
                }`}
              >
                <span>🐛 Thử thách sửa lỗi</span>
                <span className="rounded-full bg-amber-500/20 px-1.5 py-0.5 text-[10px] font-mono font-bold text-amber-600 dark:text-amber-400">
                  {exercises.filter(e => e.tags?.includes("debugging")).length}
                </span>
              </button>
            </div>

            <p className="text-xs font-medium text-muted-foreground">
              Hiển thị <span className="font-bold text-foreground">{filtered.length}</span> bài tập
            </p>
          </div>

          {/* Search & Topic Filters */}
          <div className="flex flex-wrap items-center gap-3">
            <div className="relative min-w-[220px] flex-1">
              <Search className="absolute left-3.5 top-3 h-4 w-4 text-muted-foreground" />
              <Input
                aria-label="Tìm kiếm bài tập"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Tìm kiếm theo tên bài, chủ đề, từ khóa..."
                className="h-10 pl-10 text-xs rounded-xl border-border/80 bg-background"
              />
              {search && (
                <button aria-label="Xóa tìm kiếm" onClick={() => setSearch("")} className="absolute right-3.5 top-3 text-muted-foreground hover:text-foreground">
                  <X className="h-4 w-4" />
                </button>
              )}
            </div>

            <label className="flex h-10 items-center gap-2 rounded-xl border border-border/80 bg-background px-3 text-xs shadow-sm">
              <ListFilter className="h-4 w-4 text-primary" />
              <select
                aria-label="Lọc chủ đề"
                className="max-w-44 bg-transparent outline-none font-medium"
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
              >
                <option value="all">Mọi chủ đề ({topics.length})</option>
                {topics.map((t) => (
                  <option key={t} value={t}>{t}</option>
                ))}
              </select>
            </label>

            <select
              aria-label="Lọc trạng thái"
              value={status}
              onChange={(e) => setStatus(e.target.value)}
              className="h-10 rounded-xl border border-border/80 bg-background px-3 text-xs shadow-sm font-medium outline-none"
            >
              <option value="all">Mọi trạng thái</option>
              <option value="not_started">Chưa làm</option>
              <option value="in_progress">Đang làm</option>
              <option value="completed">Đã đạt 100đ</option>
            </select>

            <label className="flex h-10 items-center gap-2 rounded-xl border border-border/80 bg-background px-3 text-xs shadow-sm">
              <ArrowDownWideNarrow className="h-4 w-4 text-primary" />
              <select
                aria-label="Sắp xếp bài tập"
                value={sort}
                onChange={(e) => setSort(e.target.value)}
                className="bg-transparent outline-none font-medium"
              >
                <option value="difficulty">Độ khó tăng dần</option>
                <option value="score">Điểm cao nhất</option>
                <option value="name">Tên A – Z</option>
              </select>
            </label>
          </div>
        </div>

        {/* Exercises List / Table */}
        {query.isPending ? (
          <div className="p-10"><PageLoading label="Đang tải kho bài tập..." /></div>
        ) : query.isError ? (
          <div className="p-8"><PageError retry={() => { void query.refetch(); }} /></div>
        ) : !filtered.length ? (
          <div className="space-y-4 p-10 text-center">
            <EmptyState
              title={hasFilter ? "Không tìm thấy bài tập phù hợp" : "Kho bài tập đang trống"}
              description={hasFilter ? "Thử bỏ bớt từ khóa tìm kiếm hoặc đặt lại bộ lọc độ khó." : "Dữ liệu đang được tải từ máy chủ."}
            />
            {hasFilter && (
              <Button variant="outline" size="sm" onClick={clear} className="rounded-xl">
                Xóa tất cả bộ lọc
              </Button>
            )}
          </div>
        ) : (
          <>
            {/* Table Header */}
            <div className="hidden grid-cols-[48px_1fr_120px_110px_110px] gap-4 border-b border-border/80 bg-muted/40 px-6 py-3 text-[11px] font-bold uppercase tracking-wider text-muted-foreground lg:grid">
              <span>#</span>
              <span>Bài tập & Chủ đề</span>
              <span>Độ khó</span>
              <span>Điểm tốt nhất</span>
              <span className="text-right">Hành động</span>
            </div>

            {/* Table Rows (Using .divide-y > div so E2E test locator matches cleanly) */}
            <div className="divide-y divide-border/70">
              {filtered.map((ex, i) => (
                <div
                  key={ex.id}
                  className="group grid grid-cols-[36px_1fr] items-center gap-x-3 gap-y-3 px-5 py-4 transition-colors hover:bg-muted/40 lg:grid-cols-[48px_1fr_120px_110px_110px] lg:gap-4 lg:px-6"
                >
                  {/* Status Indicator / Index */}
                  <div className="self-start pt-0.5 lg:self-center lg:pt-0">
                    {ex.status === "completed" ? (
                      <span title="Đã hoàn thành 100đ">
                        <CheckCircle2 className="h-5 w-5 text-emerald-500" />
                      </span>
                    ) : ex.status === "in_progress" ? (
                      <span title="Đang làm">
                        <CircleDashed className="h-5 w-5 text-amber-500 animate-spin" style={{ animationDuration: "8s" }} />
                      </span>
                    ) : (
                      <span className="font-mono text-xs font-semibold text-muted-foreground/60">
                        {String(i + 1).padStart(2, "0")}
                      </span>
                    )}
                  </div>

                  {/* Title & Description & Tags */}
                  <div className="min-w-0">
                    <Link
                      to={`/lab?exercise=${ex.id}`}
                      className="text-sm font-bold text-foreground transition-colors hover:text-primary"
                    >
                      {ex.title}
                    </Link>
                    <p className="mt-1 line-clamp-1 text-xs text-muted-foreground leading-relaxed">
                      {ex.description}
                    </p>
                    <div className="mt-2 flex flex-wrap items-center gap-2">
                      {ex.tags?.includes("debugging") && (
                        <span className="rounded-md border border-amber-500/40 bg-amber-500/15 px-2 py-0.5 text-[10px] font-bold text-amber-600 dark:text-amber-400">
                          🐛 Thử thách sửa lỗi
                        </span>
                      )}
                      <span className="rounded-md bg-primary/10 px-2 py-0.5 text-[10px] font-semibold text-primary">
                        {ex.topic}
                      </span>
                      {ex.tags.slice(0, 3).map((t) => (
                        <span key={t} className="rounded-md border border-border/80 bg-muted/40 px-1.5 py-0.5 font-mono text-[9px] text-muted-foreground">
                          #{t}
                        </span>
                      ))}
                      <span className="text-[10px] text-muted-foreground flex items-center gap-1">
                        <Clock className="h-3 w-3" /> {ex.time_limit || 3}s
                      </span>
                      <span className="text-[10px] text-muted-foreground">
                        {ex.test_count || 8} tests
                      </span>
                    </div>
                  </div>

                  {/* Difficulty Badge */}
                  <div className="col-start-2 flex items-center justify-between gap-3 lg:col-start-auto lg:block">
                    <DifficultyBadge difficulty={ex.difficulty} />
                    <span className="text-xs lg:hidden">
                      {ex.status === "not_started" || !ex.status ? (
                        <span className="text-muted-foreground text-xs">Chưa làm</span>
                      ) : (
                        <strong className={ex.best_score === 100 ? "text-emerald-500 font-mono" : "font-mono"}>
                          {ex.best_score ?? 0}/100đ
                        </strong>
                      )}
                    </span>
                  </div>

                  {/* Best Score Desktop */}
                  <div className="hidden text-xs lg:block">
                    {ex.status === "not_started" || !ex.status ? (
                      <span className="text-muted-foreground font-mono">—</span>
                    ) : (
                      <div className="flex items-center gap-1.5 font-mono">
                        {ex.best_score === 100 && <Award className="h-4 w-4 text-emerald-500" />}
                        <span className={`font-bold ${ex.best_score === 100 ? "text-emerald-600 dark:text-emerald-400" : "text-foreground"}`}>
                          {ex.best_score ?? 0}
                        </span>
                        <span className="text-[10px] text-muted-foreground">/ 100</span>
                      </div>
                    )}
                  </div>

                  {/* Action Button */}
                  <Button
                    asChild
                    variant={ex.status === "completed" ? "ghost" : ex.status === "in_progress" ? "default" : "outline"}
                    size="sm"
                    className="col-start-2 mt-1 h-8 w-fit text-xs font-semibold rounded-lg lg:col-start-auto lg:mt-0 lg:w-full transition-all"
                  >
                    <Link to={`/lab?exercise=${ex.id}`}>
                      {ex.status === "completed" ? "Ôn tập" : ex.status === "in_progress" ? "Tiếp tục" : "Làm bài"}
                      <ArrowRight className="ml-1.5 h-3 w-3" />
                    </Link>
                  </Button>
                </div>
              ))}
            </div>
          </>
        )}
      </section>

      {/* Footer Info */}
      <div className="flex items-center justify-center gap-2 text-xs text-muted-foreground">
        <Code2 className="h-4 w-4 text-primary" />
        <span>Tất cả các bài tập được chạy trong Sandbox Python 3.13 an toàn và chấm bằng bộ test tự động.</span>
      </div>
    </div>
  );
}
