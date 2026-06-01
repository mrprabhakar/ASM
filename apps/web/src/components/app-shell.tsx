import Link from "next/link";
import {
  AppWindow,
  Bell,
  Bot,
  CircleHelp,
  Search,
  Settings,
  Shield,
  User,
} from "lucide-react";

import { navItems } from "@/lib/mock-data";

type AppShellProps = {
  children: React.ReactNode;
  active: string;
};

export function AppShell({ children, active }: AppShellProps) {
  return (
    <div className="min-h-screen bg-asm-background text-asm-text">
      <aside className="fixed left-0 top-0 z-50 hidden h-full w-64 flex-col border-r border-asm-outline-variant bg-asm-surface-low md:flex">
        <div className="flex items-center gap-3 border-b border-asm-outline-variant/70 p-6">
          <div className="flex h-10 w-10 items-center justify-center rounded-md border border-asm-primary/30 bg-asm-primary-container/20 text-asm-primary">
            <Shield className="h-5 w-5" aria-hidden="true" />
          </div>
          <div>
            <h1 className="text-xl font-bold leading-6 text-asm-primary">ASM Intel</h1>
            <p className="font-mono text-[10px] uppercase tracking-wider text-asm-muted">Vigilant Sentinel</p>
          </div>
        </div>

        <nav className="flex-1 space-y-1 overflow-y-auto px-3 py-6">
          {navItems.map((item) => {
            const isActive = item.label === active;
            return (
              <Link
                key={item.label}
                href={item.href}
                className={`flex items-center gap-3 rounded-md px-4 py-2.5 text-sm transition-colors ${
                  isActive
                    ? "border-r-4 border-asm-primary bg-asm-primary-container/10 text-asm-primary"
                    : "text-asm-muted hover:bg-asm-surface-highest/50 hover:text-asm-text"
                }`}
              >
                <item.icon className="h-5 w-5" aria-hidden="true" />
                {item.label}
              </Link>
            );
          })}
        </nav>

        <div className="space-y-3 border-t border-asm-outline-variant/70 p-4">
          <button className="flex w-full items-center justify-center gap-2 rounded-md border border-asm-primary/30 bg-asm-primary/10 px-4 py-2 text-sm font-medium text-asm-primary">
            <Bot className="h-4 w-4" aria-hidden="true" />
            AI Copilot
          </button>
          <div className="space-y-1 text-sm text-asm-muted">
            <a className="flex items-center gap-3 rounded-md px-3 py-2 hover:bg-asm-surface-highest/50" href="#">
              <CircleHelp className="h-4 w-4" aria-hidden="true" />
              Support
            </a>
            <a className="flex items-center gap-3 rounded-md px-3 py-2 hover:bg-asm-surface-highest/50" href="#">
              <User className="h-4 w-4" aria-hidden="true" />
              Account
            </a>
          </div>
        </div>
      </aside>

      <header className="fixed right-0 top-0 z-40 hidden h-16 w-[calc(100%-16rem)] items-center justify-between border-b border-asm-outline-variant bg-asm-surface/80 px-6 backdrop-blur-xl md:flex">
        <div className="flex items-center gap-6">
          <div className="text-xl font-black text-asm-text">ASM Intelligence Platform</div>
          <div className="h-6 w-px bg-asm-outline-variant" />
          <nav className="flex gap-5 font-mono text-xs uppercase tracking-wider">
            <a className="border-b-2 border-asm-primary pb-1 text-asm-primary" href="#">
              Workspaces
            </a>
            <a className="text-asm-muted hover:text-asm-primary" href="#">
              Organizations
            </a>
          </nav>
        </div>
        <div className="flex items-center gap-3">
          <div className="relative hidden lg:block">
            <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-asm-muted" aria-hidden="true" />
            <input
              className="h-9 w-64 rounded-full border border-asm-outline-variant bg-asm-surface-container px-4 pl-9 text-sm text-asm-text outline-none focus:border-asm-primary focus:ring-1 focus:ring-asm-primary"
              placeholder="Search..."
            />
          </div>
          {[Bell, AppWindow, Settings].map((Icon, index) => (
            <button
              key={index}
              className="flex h-9 w-9 items-center justify-center rounded-full text-asm-muted hover:bg-asm-surface-highest/50 hover:text-asm-primary"
              aria-label="Toolbar action"
            >
              <Icon className="h-4 w-4" aria-hidden="true" />
            </button>
          ))}
          <button className="flex h-9 items-center gap-2 rounded-md bg-asm-primary px-3 text-sm font-medium text-asm-background">
            <Bot className="h-4 w-4" aria-hidden="true" />
            AI Copilot
          </button>
          <div className="flex h-8 w-8 items-center justify-center rounded-full border border-asm-outline-variant bg-asm-surface-highest text-xs font-bold">
            JD
          </div>
        </div>
      </header>

      <main className="min-h-screen pt-0 md:ml-64 md:pt-16">{children}</main>
    </div>
  );
}

