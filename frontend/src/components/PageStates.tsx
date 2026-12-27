import { AlertCircle, BookOpen, Loader2, RefreshCw } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";

export function PageLoading({ label = "Đang tải dữ liệu..." }: { label?: string }) {
  return <div role="status" className="flex min-h-56 items-center justify-center gap-3 text-sm text-muted-foreground"><Loader2 className="h-5 w-5 animate-spin text-primary" />{label}</div>;
}

export function PageError({ retry, message = "Không thể kết nối máy chủ. Kiểm tra backend rồi thử lại." }: { retry?: () => void; message?: string }) {
  return <div role="alert" className="surface-card flex min-h-52 flex-col items-center justify-center gap-3 p-6 text-center"><AlertCircle className="h-8 w-8 text-destructive" /><p className="text-sm text-muted-foreground">{message}</p>{retry && <Button variant="outline" size="sm" onClick={retry}><RefreshCw className="mr-2 h-3.5 w-3.5" />Thử lại</Button>}</div>;
}

export function EmptyState({ title, description }: { title: string; description?: string }) {
  return <div className="flex min-h-40 flex-col items-center justify-center rounded-xl border border-dashed p-6 text-center"><BookOpen className="mb-3 h-7 w-7 text-muted-foreground/60" /><p className="text-sm font-medium">{title}</p>{description && <p className="mt-1 max-w-sm text-xs leading-relaxed text-muted-foreground">{description}</p>}</div>;
}

export function DifficultyBadge({ difficulty }: { difficulty: string }) {
  const style = difficulty === "Dễ" ? "difficulty-easy" : difficulty === "Khó" ? "difficulty-hard" : "difficulty-medium";
  return <Badge variant="outline" className={style + " whitespace-nowrap px-2 py-0.5 text-[11px] font-medium"}>{difficulty}</Badge>;
}

