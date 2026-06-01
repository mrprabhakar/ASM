import Link from "next/link";
import { Bot, Database, Download, Edit, History, Send, ShieldAlert, Tag, UserRound } from "lucide-react";

import { AppShell } from "@/components/app-shell";

const findings = [
  {
    title: "Exposed Database Cluster",
    severity: "CRITICAL",
    description: "Direct internet access detected to port 5432 without IP restriction.",
    tone: "text-asm-error border-asm-error/20 bg-asm-error/10",
  },
  {
    title: "Expiring Certificate",
    severity: "HIGH",
    description: "TLS certificate expires in less than 7 days.",
    tone: "text-amber-300 border-amber-400/20 bg-amber-400/10",
  },
  {
    title: "Unused S3 Bucket",
    severity: "MEDIUM",
    description: "Associated backup bucket has had no read/write activity in 90 days.",
    tone: "text-asm-secondary border-asm-secondary/20 bg-asm-secondary/10",
  },
];

const timeline = [
  ["2 MINS AGO", "Asset seen in scan via AWS Discovery Probe", "primary"],
  ["1 HR AGO", "Risk score increased from 45 to 98", "critical"],
  ["YESTERDAY, 14:30", "Owner changed from NetOps to DevOps by system_sync", "neutral"],
];

export default async function AssetDetailsPage({ params }: { params: Promise<{ assetId: string }> }) {
  const { assetId } = await params;
  const assetName = decodeURIComponent(assetId);

  return (
    <AppShell active="Attack Surface">
      <div className="min-h-screen p-4 md:p-8">
        <div className="flex gap-6">
          <div className="mx-auto flex max-w-7xl flex-1 flex-col gap-6">
            <div className="flex flex-col gap-4 lg:flex-row lg:items-start lg:justify-between">
              <div>
                <Link href="/assets" className="mb-3 inline-flex font-mono text-xs uppercase tracking-wider text-asm-primary">
                  Attack Surface
                </Link>
                <div className="flex items-center gap-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-md border border-asm-outline-variant bg-asm-surface-container text-asm-muted">
                    <Database className="h-5 w-5" aria-hidden="true" />
                  </div>
                  <div>
                    <h2 className="text-3xl font-semibold leading-tight">{assetName}</h2>
                    <div className="mt-1 flex items-center gap-3 text-sm text-asm-muted">
                      <span className="font-mono">Domain</span>
                      <span className="h-1 w-1 rounded-full bg-asm-outline-variant" />
                      <span>DevOps Team</span>
                    </div>
                  </div>
                </div>
              </div>

              <div className="flex flex-wrap items-center gap-3">
                <span className="flex items-center gap-2 rounded-full border border-asm-error/30 bg-asm-error/10 px-3 py-1.5 text-sm text-asm-error">
                  <ShieldAlert className="h-4 w-4" aria-hidden="true" />
                  At Risk
                </span>
                <div className="flex items-center gap-2 rounded-md border border-asm-outline-variant bg-asm-surface-container px-4 py-1.5">
                  <span className="text-sm text-asm-muted">Risk Score</span>
                  <span className="text-lg font-bold text-asm-error">98</span>
                  <span className="rounded-md bg-asm-error/10 px-1.5 py-0.5 font-mono text-xs text-asm-error">CRITICAL</span>
                </div>
                <button className="flex h-10 items-center gap-2 rounded-md border border-asm-outline-variant bg-asm-surface-container px-4 text-sm">
                  <Edit className="h-4 w-4" aria-hidden="true" />
                  Edit
                </button>
                <button className="flex h-10 items-center gap-2 rounded-md bg-asm-primary px-4 text-sm font-medium text-asm-background">
                  <Download className="h-4 w-4" aria-hidden="true" />
                  Download Report
                </button>
              </div>
            </div>

            <div className="grid gap-6 lg:grid-cols-3">
              <div className="space-y-6">
                <section className="glass-panel rounded-xl p-5">
                  <h3 className="mb-4 flex items-center gap-2 border-b border-asm-outline-variant pb-3 text-lg font-semibold">
                    <Database className="h-5 w-5 text-asm-primary" aria-hidden="true" />
                    Asset Metadata
                  </h3>
                  <div className="space-y-3 text-sm">
                    {[
                      ["IP Address", "10.0.1.45"],
                      ["Provider", "AWS"],
                      ["Region", "us-east-1"],
                      ["Last Seen", "2 mins ago"],
                      ["Created", "12 Oct 2023"],
                    ].map(([label, value]) => (
                      <div key={label} className="flex items-center justify-between">
                        <span className="text-asm-muted">{label}</span>
                        <span className="font-mono">{value}</span>
                      </div>
                    ))}
                  </div>
                </section>

                <section className="glass-panel rounded-xl p-5">
                  <h3 className="mb-4 flex items-center gap-2 border-b border-asm-outline-variant pb-3 text-lg font-semibold">
                    <UserRound className="h-5 w-5 text-asm-primary" aria-hidden="true" />
                    Ownership & Tags
                  </h3>
                  <div className="space-y-3 text-sm">
                    <div className="flex items-center justify-between">
                      <span className="text-asm-muted">Owner</span>
                      <span>DevOps Team</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-asm-muted">Primary Contact</span>
                      <span className="flex items-center gap-2">
                        <span className="flex h-5 w-5 items-center justify-center rounded-full border border-asm-outline-variant bg-asm-surface-highest text-[10px]">
                          JD
                        </span>
                        Jane Doe
                      </span>
                    </div>
                    <div>
                      <span className="mb-2 block text-asm-muted">Tags</span>
                      <div className="flex flex-wrap gap-2">
                        {["Production", "PCI", "High-Value"].map((tag) => (
                          <span key={tag} className="flex items-center gap-1 rounded-md border border-asm-outline-variant bg-asm-surface-container px-2 py-1 text-xs">
                            <Tag className="h-3 w-3" aria-hidden="true" />
                            {tag}
                          </span>
                        ))}
                      </div>
                    </div>
                  </div>
                </section>
              </div>

              <div className="space-y-6 lg:col-span-2">
                <section className="glass-panel overflow-hidden rounded-xl">
                  <div className="flex items-center justify-between border-b border-asm-outline-variant bg-asm-surface-lowest/50 p-5">
                    <h3 className="flex items-center gap-2 text-lg font-semibold">
                      <ShieldAlert className="h-5 w-5 text-asm-error" aria-hidden="true" />
                      Associated Risks
                    </h3>
                    <button className="text-sm text-asm-primary">View All Findings</button>
                  </div>
                  <div>
                    {findings.map((finding) => (
                      <div key={finding.title} className="flex items-start gap-4 border-b border-asm-outline-variant/50 p-4 last:border-b-0 hover:bg-asm-surface-container/50">
                        <div className={`mt-1 flex h-8 w-8 items-center justify-center rounded-full ${finding.tone}`}>
                          <ShieldAlert className="h-4 w-4" aria-hidden="true" />
                        </div>
                        <div className="flex-1">
                          <div className="mb-1 flex items-start justify-between gap-3">
                            <h4 className="font-medium">{finding.title}</h4>
                            <span className={`rounded-md border px-2 py-0.5 font-mono text-xs ${finding.tone}`}>{finding.severity}</span>
                          </div>
                          <p className="text-sm text-asm-muted">{finding.description}</p>
                        </div>
                      </div>
                    ))}
                  </div>
                </section>

                <section className="glass-panel rounded-xl p-5">
                  <h3 className="mb-4 flex items-center gap-2 border-b border-asm-outline-variant pb-3 text-lg font-semibold">
                    <History className="h-5 w-5 text-asm-primary" aria-hidden="true" />
                    Activity Timeline
                  </h3>
                  <div className="relative pl-4">
                    <div className="absolute bottom-2 left-[19px] top-2 w-px bg-asm-outline-variant/60" />
                    <div className="space-y-6">
                      {timeline.map(([time, summary, tone]) => (
                        <div key={time} className="relative flex gap-4">
                          <span className={`relative z-10 mt-1.5 h-2 w-2 rounded-full ring-4 ring-asm-background ${tone === "critical" ? "bg-asm-error" : tone === "primary" ? "bg-asm-primary" : "bg-asm-outline"}`} />
                          <div className="flex-1">
                            <div className={`mb-1 font-mono text-xs ${tone === "primary" ? "text-asm-primary" : "text-asm-muted"}`}>{time}</div>
                            <div className="rounded-md border border-asm-outline-variant bg-asm-surface-container p-3 text-sm">{summary}</div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                </section>
              </div>
            </div>
          </div>

          <aside className="glass-panel sticky top-24 hidden h-[calc(100vh-8rem)] w-80 flex-shrink-0 flex-col overflow-hidden rounded-xl xl:flex">
            <div className="flex items-center justify-between border-b border-asm-outline-variant bg-asm-surface-highest/50 p-4">
              <div className="flex items-center gap-2 text-asm-primary">
                <Bot className="h-5 w-5" aria-hidden="true" />
                <span className="text-sm font-semibold">ASM Copilot</span>
              </div>
            </div>
            <div className="flex-1 space-y-4 overflow-y-auto p-4 text-sm">
              <div className="rounded-lg border border-asm-outline-variant bg-asm-surface-lowest p-3 text-xs text-asm-muted">
                Context loaded: <span className="font-mono text-asm-primary">{assetName}</span>
              </div>
              <div className="flex gap-3">
                <div className="flex h-6 w-6 flex-shrink-0 items-center justify-center rounded-full bg-asm-primary/20">
                  <Bot className="h-3.5 w-3.5 text-asm-primary" aria-hidden="true" />
                </div>
                <div className="rounded-lg rounded-tl-none border border-asm-outline-variant bg-asm-surface-container p-3">
                  A new critical finding appeared 1 hour ago. The database port is exposed. Create a ticket or isolate the asset after approval?
                </div>
              </div>
            </div>
            <div className="border-t border-asm-outline-variant bg-asm-surface-highest/30 p-3">
              <div className="relative">
                <input className="h-10 w-full rounded-full border border-asm-outline-variant bg-asm-surface-container px-4 pr-10 text-sm outline-none focus:border-asm-primary" placeholder="Ask Copilot..." />
                <button className="absolute right-2 top-1/2 flex h-7 w-7 -translate-y-1/2 items-center justify-center rounded-full bg-asm-primary text-asm-background" aria-label="Send">
                  <Send className="h-3.5 w-3.5" aria-hidden="true" />
                </button>
              </div>
              <div className="mt-2 flex gap-2 px-1">
                {["Isolate", "Create Ticket"].map((action) => (
                  <button key={action} className="rounded-md border border-asm-outline-variant bg-asm-surface-container px-2 py-1 font-mono text-[10px] uppercase tracking-wider text-asm-muted">
                    {action}
                  </button>
                ))}
              </div>
            </div>
          </aside>
        </div>
      </div>
    </AppShell>
  );
}
