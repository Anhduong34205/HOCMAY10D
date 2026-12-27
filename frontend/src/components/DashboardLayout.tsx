import { useEffect, type CSSProperties } from "react";
import { Link, useLocation } from "react-router-dom";
import { ChevronRight, Code2, Cpu, ShieldCheck } from "lucide-react";
import { SidebarProvider, SidebarTrigger } from "@/components/ui/sidebar";
import { AppSidebar } from "@/components/AppSidebar";
import { ThemeToggle } from "@/components/ThemeToggle";
import { GlobalChatBubble } from "@/components/GlobalChatBubble";

const titles: Record<string, string> = {
  "/": "Tổng quan",
  "/learning-path": "Lộ trình học",
  "/lab": "Phòng thực hành IDE",
  "/exercises": "Kho bài tập",
  "/documents": "Thư viện kiến thức",
  "/profile": "Hồ sơ học tập"
};

export function DashboardLayout({ children }: { children: React.ReactNode }) {
  const { pathname } = useLocation();
  const isLab = pathname === "/lab";

  useEffect(() => {
    document.title = (titles[pathname] || "Không tìm thấy trang") + " · VivaCode";
  }, [pathname]);

  return (
    <SidebarProvider
      defaultOpen={!isLab}
      style={{ "--sidebar-width": "14.5rem", "--sidebar-width-icon": "3.5rem" } as CSSProperties}
    >
      <a
        href="#main-content"
        className="sr-only fixed left-4 top-4 z-50 rounded bg-primary px-4 py-2 text-primary-foreground focus:not-sr-only"
      >
        Đi đến nội dung
      </a>
      <AppSidebar />
      <div className={"flex min-w-0 flex-1 flex-col " + (isLab ? "h-dvh overflow-hidden" : "min-h-dvh")}>
        <header
          className={
            "sticky top-0 z-20 flex shrink-0 items-center justify-between gap-3 border-b border-border/80 bg-card/95 backdrop-blur-md transition-all " +
            (isLab ? "h-11 px-3 sm:px-4" : "h-14 px-4 sm:px-6 shadow-[0_1px_2px_rgba(0,0,0,0.03)]")
          }
        >
          <div className="flex min-w-0 items-center gap-2.5">
            <SidebarTrigger
              aria-label="Mở hoặc thu gọn thanh điều hướng"
              className="h-7 w-7 rounded-lg text-muted-foreground hover:bg-muted/80 hover:text-foreground transition-colors"
            />
            <span className="h-3.5 w-px bg-border/80" />
            <Link
              to="/"
              className="hidden text-xs font-medium text-muted-foreground transition-colors hover:text-foreground sm:block"
            >
              VivaCode Workspace
            </Link>
            <ChevronRight className="hidden h-3 w-3 text-muted-foreground/50 sm:block" />
            <span className="truncate text-xs sm:text-sm font-bold tracking-tight text-foreground">
              {titles[pathname] || "Không tìm thấy trang"}
            </span>
          </div>

          <div className="flex shrink-0 items-center gap-2">
            {/* Sandbox Live Badge */}
            <div className="hidden items-center gap-1.5 rounded-full border border-emerald-500/25 bg-emerald-500/10 px-2.5 py-0.5 text-[11px] font-semibold text-emerald-600 dark:text-emerald-400 md:flex">
              <span className="relative flex h-1.5 w-1.5">
                <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-emerald-400 opacity-75" />
                <span className="relative inline-flex h-1.5 w-1.5 rounded-full bg-emerald-500" />
              </span>
              <span>Sandbox Online</span>
            </div>

            {/* Runtime Badge */}
            <span className="hidden items-center gap-1.5 rounded-lg border border-border/80 bg-muted/40 px-2 py-0.5 font-mono text-[10px] font-semibold text-muted-foreground sm:flex">
              <Cpu className="h-3 w-3 text-primary" /> Python 3.13
            </span>

            {/* Socratic AI Guard Badge */}
            <span className="hidden items-center gap-1 rounded-lg border border-primary/20 bg-primary/8 px-2 py-0.5 text-[10px] font-semibold text-primary lg:flex">
              <ShieldCheck className="h-3 w-3" /> Socratic AI
            </span>

            {/* Theme Toggle Button */}
            <ThemeToggle />

            {/* User Profile Avatar Link */}
            <Link
              to="/profile"
              aria-label="Xem hồ sơ học tập"
              className="group flex items-center gap-2 rounded-full border border-primary/20 bg-primary/5 p-0.5 pr-2.5 text-xs font-medium transition-all hover:border-primary/40 hover:bg-primary/10"
            >
              <span className="flex h-6 w-6 items-center justify-center rounded-full bg-gradient-primary text-[10px] font-bold text-white shadow-sm">
                SV
              </span>
              <span className="hidden text-[11px] font-semibold text-foreground md:inline">Hồ sơ SV</span>
            </Link>
          </div>
        </header>

        <main id="main-content" className={"min-h-0 flex-1 " + (isLab ? "overflow-hidden" : "")}>
          {children}
        </main>
        {!isLab && <GlobalChatBubble />}
      </div>
    </SidebarProvider>
  );
}
