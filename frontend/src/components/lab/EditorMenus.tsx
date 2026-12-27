import {
  Menubar,
  MenubarMenu,
  MenubarTrigger,
  MenubarContent,
  MenubarItem,
  MenubarSeparator,
  MenubarShortcut
} from "@/components/ui/menubar";

export interface EditorAction {
  id: string;
  label: string;
  shortcut?: string;
  disabled?: boolean;
  separator?: boolean;
}

export interface MenuGroup {
  label: string;
  items: EditorAction[];
}

export function EditorMenus({
  menus,
  onAction,
  compact = false
}: {
  menus: MenuGroup[];
  onAction: (id: string) => void;
  compact?: boolean;
}) {
  return (
    <Menubar
      className={
        compact
          ? "h-8 shrink-0 rounded-lg border border-border/70 bg-muted/30 px-1 gap-0 shadow-none"
          : "h-9 shrink-0 rounded-none border-x-0 border-t-0 bg-muted/20 px-3 gap-0.5"
      }
      aria-label="Menu trình soạn thảo"
    >
      {menus.map((menu) => (
        <MenubarMenu key={menu.label}>
          <MenubarTrigger className="cursor-pointer rounded-md px-2.5 py-1 text-[11px] font-semibold text-muted-foreground hover:text-foreground data-[state=open]:bg-primary/10 data-[state=open]:text-primary transition-colors">
            {menu.label}
          </MenubarTrigger>
          <MenubarContent className="min-w-56 rounded-xl border-border/80 p-1.5 shadow-large">
            {menu.items.map((item) =>
              item.separator ? (
                <MenubarSeparator key={item.id} />
              ) : (
                <MenubarItem
                  key={item.id}
                  disabled={item.disabled}
                  onSelect={() => onAction(item.id)}
                  className="cursor-pointer rounded-lg px-2.5 py-1.5 text-xs font-medium focus:bg-primary/10 focus:text-primary"
                >
                  <span>{item.label}</span>
                  {item.shortcut && (
                    <MenubarShortcut className="ml-6 rounded bg-muted px-1.5 py-0.5 font-mono text-[10px] text-muted-foreground">
                      {item.shortcut}
                    </MenubarShortcut>
                  )}
                </MenubarItem>
              )
            )}
          </MenubarContent>
        </MenubarMenu>
      ))}
    </Menubar>
  );
}
