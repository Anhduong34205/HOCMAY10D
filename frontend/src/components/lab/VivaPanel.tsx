import { useEffect, useState } from "react";
import { useMutation } from "@tanstack/react-query";
import { AlertTriangle, CheckCircle2, GraduationCap, Loader2, MessageSquareText, XCircle } from "lucide-react";
import { Button } from "@/components/ui/button";
import { answerViva, startViva, type ExecutionJob, type MultiJudge, type Viva } from "@/services/apiService";

const LEVEL_LABEL = ["Chưa đạt", "Mơ hồ", "Đúng một phần", "Hiểu tốt", "Xuất sắc"];

function JudgeBoard({ mj }: { mj: MultiJudge }) {
  const rows: [string, string, number | null][] = [
    ["J1 · Thực thi & ca biên", "Tỷ lệ vượt test có trọng số", mj.levels.j1_execution],
    ["J2 · Cấu trúc mã nguồn (AST)", "Đúng yêu cầu chương, độ phức tạp hợp lý", mj.levels.j2_structure],
    ["J3 · Vấn đáp Code Viva", "Giải thích được code của chính mình", mj.levels.j3_viva],
  ];
  return (
    <div className="space-y-2 rounded-xl border border-border/70 bg-card p-3">
      <p className="text-xs font-bold text-foreground">Hội đồng 3 giám khảo</p>
      {rows.map(([name, desc, level]) => (
        <div key={name} className="flex items-center gap-2 text-xs">
          <div className="min-w-0 flex-1">
            <p className="font-semibold text-foreground">{name}</p>
            <p className="text-[11px] text-muted-foreground">{desc}</p>
          </div>
          <span className="font-mono font-bold text-primary">{level == null ? "—" : `${level}/4`}</span>
        </div>
      ))}
      {mj.j2_detail?.checks && (
        <ul className="space-y-0.5 border-t border-dashed border-border/70 pt-2 text-[11px] text-muted-foreground">
          {mj.j2_detail.checks.map((c) => (
            <li key={c.name} className="flex items-center gap-1.5">
              {c.ok ? <CheckCircle2 size={11} className="text-emerald-500" /> : <XCircle size={11} className="text-destructive" />}
              {c.name}
            </li>
          ))}
        </ul>
      )}
      <div className="flex flex-wrap items-end justify-between gap-2 border-t border-border/70 pt-2 text-xs">
        <span className="text-muted-foreground">
          Hệ số tự lực C<sub>hint</sub> = {mj.c_hint.toFixed(2)}
          {mj.max_hint_level > 0 && ` (đã mở gợi ý cấp ${mj.max_hint_level})`}
        </span>
        {mj.total_score_10 != null ? (
          <span className="text-right">
            <span className="font-mono text-lg font-extrabold text-primary">{mj.total_score_10.toFixed(2)}</span>
            <span className="text-muted-foreground">/10 · CI [{mj.ci_low}–{mj.ci_high}]</span>
          </span>
        ) : (
          <span className="text-muted-foreground">Điểm tổng hợp có sau khi vấn đáp</span>
        )}
      </div>
      {mj.needs_teacher_review && (
        <p className="flex items-start gap-1.5 rounded-lg bg-amber-500/10 p-2 text-[11px] text-amber-700 dark:text-amber-400">
          <AlertTriangle size={13} className="mt-0.5 shrink-0" />
          Code đạt 100% test nhưng phần vấn đáp chưa thể hiện được sự hiểu bài. Bài nộp đã được chuyển cho giảng viên xem xét.
        </p>
      )}
    </div>
  );
}

/** Pha P4 Code Viva: tự mở sau khi nộp bài đạt 100%, sinh viên phải giải thích code của mình (Luật L5). */
export default function VivaPanel({ job }: { job: ExecutionJob }) {
  const [viva, setViva] = useState<Viva | null>(null);
  const [answers, setAnswers] = useState<string[]>([]);
  const accepted = job.verdict === "Accepted" && Boolean(job.submission_id);

  const start = useMutation({
    mutationFn: () => startViva(job.submission_id!),
    onSuccess: (v) => {
      setViva(v);
      setAnswers(v.answers ?? v.questions.map(() => ""));
    },
  });
  const submit = useMutation({ mutationFn: () => answerViva(viva!.id, answers), onSuccess: setViva });

  useEffect(() => {
    setViva(null);
    setAnswers([]);
    if (accepted) start.mutate();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [job.submission_id, accepted]);

  const mj = viva?.result?.multi_judge ?? job.multi_judge;
  if (!accepted) return mj && !mj.error ? <JudgeBoard mj={mj} /> : null;

  return (
    <div className="space-y-3">
      <div className="space-y-3 rounded-xl border border-primary/30 bg-primary/5 p-3">
        <div className="flex items-center gap-2">
          <GraduationCap size={16} className="text-primary" />
          <p className="text-xs font-bold text-foreground">Vấn đáp Code Viva: giải thích code của bạn</p>
        </div>
        <p className="text-[11px] text-muted-foreground">
          Bài của bạn đã qua toàn bộ test. Để hoàn tất, hãy trả lời {viva?.questions.length ?? 3} câu hỏi ngắn bằng lời của bạn.
          Phần này chiếm 25% điểm tổng hợp và giúp xác nhận bạn thực sự hiểu bài.
        </p>

        {start.isPending && (
          <p className="flex items-center gap-2 text-xs text-muted-foreground">
            <Loader2 size={13} className="animate-spin" /> Giám khảo đang đọc code và chuẩn bị câu hỏi...
          </p>
        )}
        {start.isError && (
          <div className="flex items-center justify-between gap-2 text-xs text-destructive">
            Chưa tạo được câu hỏi vấn đáp.
            <Button size="sm" variant="outline" className="h-7 text-xs" onClick={() => start.mutate()}>Thử lại</Button>
          </div>
        )}

        {viva?.questions.map((q, i) => {
          const graded = viva.result?.per_question[i];
          return (
            <div key={q.index} className="space-y-1.5">
              <p className="whitespace-pre-wrap text-xs font-semibold text-foreground">
                {q.index}. {q.question}
              </p>
              <textarea
                value={answers[i] ?? ""}
                disabled={viva.status === "graded" || submit.isPending}
                onChange={(e) => setAnswers((prev) => prev.map((a, j) => (j === i ? e.target.value : a)))}
                rows={3}
                maxLength={3000}
                placeholder="Trả lời bằng lời của bạn, có thể nhắc tới dòng code, biến, ví dụ đầu vào..."
                className="w-full resize-y rounded-lg border border-border bg-background p-2 text-xs focus:outline-none focus:ring-2 focus:ring-primary/30 disabled:opacity-80"
              />
              {graded && (
                <p className="flex items-start gap-1.5 text-[11px] text-muted-foreground">
                  <MessageSquareText size={12} className="mt-0.5 shrink-0 text-primary" />
                  <span>
                    <b className="text-foreground">{graded.level}/4 · {LEVEL_LABEL[graded.level]}</b> · {graded.feedback}
                  </span>
                </p>
              )}
            </div>
          );
        })}

        {viva && viva.status !== "graded" && (
          <Button
            size="sm"
            className="w-full rounded-xl text-xs font-semibold"
            disabled={submit.isPending || answers.some((a) => !a.trim())}
            onClick={() => submit.mutate()}
          >
            {submit.isPending ? <Loader2 size={13} className="mr-1.5 animate-spin" /> : null}
            {submit.isPending ? "Giám khảo đang chấm..." : "Nộp câu trả lời vấn đáp"}
          </Button>
        )}
        {submit.isError && <p className="text-xs text-destructive">Chưa gửi được câu trả lời, hãy thử lại.</p>}
      </div>
      {mj && !mj.error && <JudgeBoard mj={mj} />}
    </div>
  );
}
