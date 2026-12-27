import { Link } from "react-router-dom";
import { ArrowLeft, Code2 } from "lucide-react";
import { Button } from "@/components/ui/button";

export default function NotFound() {
  return <div className="flex min-h-[calc(100dvh-4rem)] flex-col items-center justify-center p-8 text-center"><div className="stat-icon mb-6 h-16 w-16"><Code2 className="h-8 w-8" /></div><p className="font-mono text-sm font-semibold text-primary">404 · Không tìm thấy trang</p><h1 className="mt-4 text-3xl font-bold tracking-tight">Có vẻ bạn đi hơi xa rồi.</h1><p className="mt-3 max-w-md text-sm leading-relaxed text-muted-foreground">Trang này không tồn tại hoặc đã thay đổi đường dẫn. Hãy quay về không gian học tập để tiếp tục.</p><Button asChild className="mt-7"><Link to="/"><ArrowLeft className="mr-2 h-4 w-4" />Về trang tổng quan</Link></Button></div>;
}

