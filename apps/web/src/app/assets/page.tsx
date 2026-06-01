import Link from "next/link";
import { Bot, Download, Filter, Plus, Search, Send, X } from "lucide-react";

import { AppShell } from "@/components/app-shell";
import { assets } from "@/lib/mock-data";

export default function AssetsPage() {
  return (
    <AppShell active="Attack Surface">
      <div className="flex h-screen flex-col overflow-hidden bg-asm-background pt-16 md:pt-0">
        <div className="border-b border-asm-outline-variant/40 bg-asm-background px-4 py-5 md:px-8">
          <div className="flex flex-col gap-4 lg:flex-row lg:items-end lg:justify-between">
            <div>
              <h2 className="text-3xl font-semibold">Asset Inventory</h2>
              <p className="mt-1 text-sm text-asm-muted">Manage and investigate discovered attack surface assets.</p>
            </div>
            <div className="flex gap-2">
              <button className="flex h-10 items-center gap-2 rounded-md border border-asm-primary px-4 text-sm font-medium text-asm-primary">
                <Download className="h-4 w-4" aria-hidden="true" />
                Export
              </button>
              <button className="flex h-10 items-center gap-2 rounded-md bg-asm-primary px-4 text-sm font-medium text-asm-background">
                <Plus className="h-4 w-4" aria-hidden="true" />
                Add Asset
              </button>
            </div>
          </div>

          <div className="glass-panel mt-5 flex flex-wrap items-center justify-between gap-3 rounded-lg p-4">
            <div className="flex min-w-72 flex-1 gap-2">
              <div className="relative flex-1">
                <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-asm-muted" aria-hidden="true" />
                <input
                  className="h-10 w-full rounded-md border border-asm-outline-variant bg-asm-surface-container px-3 pl-9 text-sm outline-none focus:border-asm-primary focus:ring-2 focus:ring-asm-primary/30"
                  placeholder="Search by IP, domain, or tag..."
                />
              </div>
              <button className="flex h-10 items-center gap-2 rounded-md border border-asm-outline-variant bg-asm-surface-container px-3 text-sm text-asm-muted">
                <Filter className="h-4 w-4" aria-hidden="true" />
                Filters (2)
              </button>
            </div>
            <div className="flex flex-wrap gap-2 font-mono text-xs">
              {["Type: Domain", "Status: At Risk"].map((chip) => (
                <span key={chip} className="flex items-center gap-1 rounded-full border border-asm-primary/20 bg-asm-primary/10 px-2 py-1 text-asm-primary">
                  {chip}
                  <X className="h-3 w-3" aria-hidden="true" />
                </span>
              ))}
            </div>
          </div>
        </div>

        <div className="flex min-h-0 flex-1">
          <div className="scrollbar-dark flex-1 overflow-auto p-4 md:p-8">
            <div className="glass-panel overflow-hidden rounded-lg">
              <table className="w-full min-w-[980px] border-collapse text-left">
                <thead className="sticky top-0 bg-asm-surface-high">
                  <tr>
                    {["Asset Name", "Type", "Risk Score", "Owner", "Status", "Last Seen", "Tags", "Actions"].map((header) => (
                      <th key={header} className="px-4 py-3 font-mono text-xs uppercase tracking-wider text-asm-muted">
                        {header}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody className="divide-y divide-asm-outline-variant/40 text-sm">
                  {assets.map((asset, index) => (
                    <tr key={asset.id} className={index === 0 ? "bg-asm-primary/5 hover:bg-asm-surface-highest/40" : "hover:bg-asm-surface-highest/40"}>
                      <td className="px-4 py-4">
                        <div className="flex items-center gap-2">
                          <asset.icon className={index === 0 ? "h-4 w-4 text-asm-primary" : "h-4 w-4 text-asm-muted"} aria-hidden="true" />
                          <span className={index === 0 ? "font-mono text-asm-primary" : "font-mono"}>{asset.name}</span>
                        </div>
                      </td>
                      <td className="px-4 py-4 text-asm-muted">{asset.type}</td>
                      <td className="px-4 py-4">
                        <span className={`rounded-md border px-2 py-1 font-mono text-xs ${asset.risk > 80 ? "border-asm-error/30 bg-asm-error/15 text-asm-error" : "border-asm-secondary/30 bg-asm-secondary/10 text-asm-secondary"}`}>
                          {asset.risk}
                        </span>
                      </td>
                      <td className="px-4 py-4">
                        <div className="flex items-center gap-2 text-asm-muted">
                          <span className="flex h-5 w-5 items-center justify-center rounded-full border border-asm-outline-variant bg-asm-surface-highest text-[10px]">{asset.ownerInitials}</span>
                          {asset.owner}
                        </div>
                      </td>
                      <td className="px-4 py-4">
                        <span className={`flex items-center gap-2 text-xs font-medium ${asset.status === "At Risk" ? "text-asm-error" : "text-emerald-300"}`}>
                          <span className={`h-2 w-2 rounded-full ${asset.status === "At Risk" ? "bg-asm-error shadow-[0_0_8px_rgba(255,180,171,0.6)]" : "bg-emerald-300"}`} />
                          {asset.status}
                        </span>
                      </td>
                      <td className="px-4 py-4 text-asm-muted">{asset.lastSeen}</td>
                      <td className="px-4 py-4">
                        <div className="flex flex-wrap gap-1">
                          {asset.tags.map((tag) => (
                            <span key={tag} className="rounded-md border border-asm-outline-variant bg-asm-surface-container px-2 py-0.5 text-[10px] text-asm-muted">
                              {tag}
                            </span>
                          ))}
                        </div>
                      </td>
                      <td className="px-4 py-4 text-right">
                        <Link href={`/assets/${encodeURIComponent(asset.id)}`} className="font-mono text-xs text-asm-primary underline">
                          Investigate
                        </Link>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <div className="flex items-center justify-between border-t border-asm-outline-variant bg-asm-surface-high px-4 py-3 font-mono text-xs text-asm-muted">
                <span>Showing 1-3 of 1,204 assets</span>
                <span>Page 1 of 402</span>
              </div>
            </div>
          </div>

          <aside className="hidden w-80 flex-col border-l border-asm-outline-variant bg-asm-surface-lowest shadow-[-4px_0_15px_rgba(0,0,0,0.2)] xl:flex">
            <div className="flex items-center justify-between border-b border-asm-outline-variant bg-asm-primary-container/5 p-4">
              <div className="flex items-center gap-2">
                <Bot className="h-5 w-5 text-asm-primary" aria-hidden="true" />
                <h3 className="text-lg font-semibold">AI Copilot</h3>
              </div>
              <X className="h-4 w-4 text-asm-muted" aria-hidden="true" />
            </div>
            <div className="flex-1 space-y-4 overflow-y-auto p-4">
              <div className="inline-flex items-center rounded-full border border-asm-outline-variant bg-asm-surface-container px-2 py-1 font-mono text-[10px] uppercase tracking-wider text-asm-muted">
                Investigating: api.internal-corp.com
              </div>
              <div className="glass-panel rounded-lg border-l-2 border-asm-error p-4">
                <h4 className="mb-2 font-mono text-sm text-asm-error">Critical Risk Detected</h4>
                <p className="text-sm leading-6 text-asm-text">Risk score surged from 42 to 98 in the last 24 hours after a new internet-facing database service was observed.</p>
              </div>
              {["Quarantine Asset", "Message Owner"].map((action) => (
                <button key={action} className="w-full rounded-md border border-asm-outline-variant bg-asm-surface-container p-3 text-left text-sm hover:bg-asm-surface-highest">
                  {action}
                  <div className="mt-1 text-xs text-asm-muted">Requires approval workflow before execution.</div>
                </button>
              ))}
            </div>
            <div className="border-t border-asm-outline-variant p-4">
              <div className="relative">
                <input className="h-10 w-full rounded-md border border-asm-outline-variant bg-asm-surface-high px-3 pr-10 text-sm outline-none focus:border-asm-primary" placeholder="Ask Copilot..." />
                <button className="absolute right-2 top-1/2 -translate-y-1/2 text-asm-primary" aria-label="Send">
                  <Send className="h-4 w-4" aria-hidden="true" />
                </button>
              </div>
            </div>
          </aside>
        </div>
      </div>
    </AppShell>
  );
}
