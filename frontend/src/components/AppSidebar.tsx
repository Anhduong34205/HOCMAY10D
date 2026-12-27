import { ArrowUpRight, BookOpen, Code2, GraduationCap, LayoutDashboard, ListChecks, Route, Sparkles, UserRound } from "lucide-react";
import { Link, NavLink, useLocation } from "react-router-dom";
import { Sidebar, SidebarContent, SidebarGroup, SidebarGroupContent, SidebarGroupLabel, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarHeader, SidebarFooter, useSidebar } from "@/components/ui/sidebar";

const items = [
  { title: "Tổng quan", url: "/", icon: LayoutDashboard },
  { title: "Lộ trình học", url: "/learning-path", icon: Route },
  { title: "Kho bài tập", url: "/exercises", icon: ListChecks, badge: "70 bài" },
  { title: "Phòng thực hành", url: "/lab", icon: Code2, badge: "IDE" },
  { title: "Thư viện kiến thức", url: "/documents", icon: BookOpen },
];

export function AppSidebar() {
  const { state, isMobile, setOpenMobile } = useSidebar();
  const collapsed = state === "collapsed" && !isMobile;
  const { pathname } = useLocation();
  const closeMobile = () => { if (isMobile) setOpenMobile(false); };

  return (
    <Sidebar collapsible="icon" className="border-sidebar-border bg-sidebar">
      <SidebarHeader className={collapsed ? "items-center py-5" : "px-5 pb-6 pt-6"}>
        <Link to="/" onClick={closeMobile} className="flex items-center gap-3 group" aria-label="VivaCode trang chủ">
          <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-gradient-primary text-white shadow-md transition-transform group-hover:scale-105">
            <Code2 className="h-5 w-5" strokeWidth={2.5} />
          </div>
          {!collapsed && (
            <div>
              <span className="text-xl font-bold tracking-tight text-foreground">
                Viva<span className="bg-gradient-to-r from-primary to-cyan-500 bg-clip-text text-transparent">Code</span>
              </span>
              <p className="text-[10px] font-medium tracking-wide text-muted-foreground">
                Learn · Practice · AI Tutor
              </p>
            </div>
          )}
        </Link>
      </SidebarHeader>

      <SidebarContent className="gap-5 px-3">
        <SidebarGroup className="py-0">
          <SidebarGroupLabel className="mb-2 text-[10px] font-bold uppercase tracking-[0.14em] text-muted-foreground/75">
            Không gian học tập
          </SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu className="gap-1.5">
              {items.map((item) => (
                <SidebarMenuItem key={item.url}>
                  <SidebarMenuButton
                    asChild
                    size="lg"
                    isActive={pathname === item.url}
                    tooltip={item.title}
                    className="h-10 rounded-xl px-3 text-[13px] font-medium transition-all data-[active=true]:bg-primary/10 data-[active=true]:font-semibold data-[active=true]:text-primary"
                  >
                    <NavLink to={item.url} end={item.url === "/"} onClick={closeMobile} className="flex items-center justify-between">
                      <div className="flex items-center gap-2.5">
                        <item.icon className="h-[18px] w-[18px] shrink-0" />
                        <span>{item.title}</span>
                      </div>
                      {!collapsed && item.badge && (
                        <span className={`rounded-md px-1.5 py-0.5 text-[9px] font-bold tracking-wide ${
                          item.badge === "IDE"
                            ? "bg-primary/10 text-primary border border-primary/20"
                            : "bg-muted text-muted-foreground"
                        }`}>
                          {item.badge}
                        </span>
                      )}
                    </NavLink>
                  </SidebarMenuButton>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>

        <SidebarGroup className="py-0">
          <SidebarGroupLabel className="mb-2 text-[10px] font-bold uppercase tracking-[0.14em] text-muted-foreground/75">
            Cá nhân hóa
          </SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu>
              <SidebarMenuItem>
                <SidebarMenuButton
                  asChild
                  tooltip="Hồ sơ học tập"
                  isActive={pathname === "/profile"}
                  className="h-10 rounded-xl px-3 text-[13px] font-medium transition-all data-[active=true]:bg-primary/10 data-[active=true]:font-semibold data-[active=true]:text-primary"
                >
                  <NavLink to="/profile" onClick={closeMobile} className="flex items-center gap-2.5">
                    <UserRound className="h-[18px] w-[18px] shrink-0" />
                    <span>Hồ sơ học tập</span>
                  </NavLink>
                </SidebarMenuButton>
              </SidebarMenuItem>
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
      </SidebarContent>

      <SidebarFooter className={collapsed ? "items-center py-5" : "space-y-4 p-4"}>
        {!collapsed && (
          <Link
            to="/lab"
            onClick={closeMobile}
            className="group relative block overflow-hidden rounded-2xl border border-primary/20 bg-gradient-hero p-4 shadow-sm transition-all hover:border-primary/40 hover:shadow-md"
          >
            <div className="flex items-center gap-2 text-primary font-semibold text-xs">
              <Sparkles className="h-4 w-4" />
              <span>Trợ lý Viva AI</span>
            </div>
            <p className="mt-1.5 text-[11px] leading-relaxed text-muted-foreground">
              Giải thích thuật toán, phân tích bug và gợi ý hướng đi 24/7.
            </p>
            <span className="mt-3 flex items-center justify-between text-[11px] font-bold text-primary group-hover:underline">
              Mở phòng thực hành <ArrowUpRight className="h-3.5 w-3.5 transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5" />
            </span>
          </Link>
        )}
        <div className={"flex items-center gap-2.5 " + (collapsed ? "justify-center" : "border-t border-border/80 px-1 pt-3")}>
          <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-primary/10 text-primary">
            <GraduationCap className="h-4 w-4" />
          </div>
          {!collapsed && (
            <div>
              <p className="text-[11px] font-semibold text-foreground">NCKH Sinh viên 2026</p>
              <p className="text-[10px] text-muted-foreground">Trợ lý AI hỗ trợ học Python</p>
            </div>
          )}
        </div>
      </SidebarFooter>
    </Sidebar>
  );
}
