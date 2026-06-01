import { AlertTriangle, Bot, Cloud, Database, Download, Gauge, Globe2, Network, Shield } from "lucide-react";

import { AppShell } from "@/components/app-shell";
import { MetricCard } from "@/components/ui/metric-card";
import { dashboardKpis } from "@/lib/mock-data";
import { fetchAssetHealth, fetchHealth } from "@/lib/api";

async function HealthStrip() {
  const reports = await Promise.allSettled([fetchHealth(), fetchAssetHealth()]);
  const dependencies = reports.flatMap((report) => (report.status === "fulfilled" ? report.value.dependencies : []));

  return (
    <div className="glass-panel rounded-lg p-4">
      <div className="mb-3 flex items-center justify-between">
        <h3 className="text-lg font-semibold">Service Readiness</h3>
        <span className="font-mono text-xs uppercase tracking-wider text-asm-primary">live</span>
      </div>
      <div className="grid gap-2 sm:grid-cols-2 xl:grid-cols-5">
        {dependencies.map((dependency, index) => (
          <div key={`${dependency.name}-${index}`} className="flex items-center justify-between rounded-md border border-asm-outline-variant bg-asm-surface-container px-3 py-2">
            <span className="text-sm capitalize text-asm-muted">{dependency.name}</span>
            <span className={`rounded-full px-2 py-0.5 font-mono text-[11px] uppercase ${dependency.status === "ok" ? "bg-emerald-400/10 text-emerald-300" : "bg-asm-error/10 text-asm-error"}`}>
              {dependency.status}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}

export default function DashboardPage() {
  return (
    <AppShell active="Dashboard">
      <div className="min-h-screen p-4 md:p-8">
        <div className="mb-6 flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
          <div>
            <h2 className="text-3xl font-semibold tracking-normal text-asm-text">Global Dashboard</h2>
            <p className="mt-1 text-sm text-asm-muted">Real-time overview of external attack surface and risk posture.</p>
          </div>
          <div className="flex gap-2">
            <button className="flex h-9 items-center gap-2 rounded-md border border-asm-outline-variant px-3 text-sm text-asm-muted hover:border-asm-primary hover:text-asm-primary">
              <Download className="h-4 w-4" aria-hidden="true" />
              Export
            </button>
            <button className="h-9 rounded-md bg-asm-surface-container px-3 text-sm text-asm-text">Last 30 Days</button>
          </div>
        </div>

        <div className="mb-6 grid grid-cols-2 gap-3 lg:grid-cols-6">
          {dashboardKpis.map((kpi) => (
            <MetricCard key={kpi.label} {...kpi} tone={kpi.tone as "primary" | "critical" | "neutral"} />
          ))}
        </div>

        <div className="mb-6 grid gap-4 lg:grid-cols-3">
          <section className="glass-panel rounded-xl p-5 lg:col-span-2">
            <div className="mb-5 flex items-center justify-between">
              <h3 className="text-xl font-semibold">Executive Summary</h3>
              <button className="text-sm font-medium text-asm-primary">View Report</button>
            </div>
            <div className="grid gap-6 md:grid-cols-2">
              <div className="flex flex-col items-center justify-center rounded-lg border border-asm-outline-variant/60 bg-asm-surface-lowest p-5">
                <div className="relative flex h-48 w-48 items-center justify-center">
                  <svg className="h-full w-full -rotate-90" viewBox="0 0 100 100" aria-hidden="true">
                    <circle cx="50" cy="50" r="40" fill="transparent" stroke="#1b2026" strokeWidth="8" />
                    <circle cx="50" cy="50" r="40" fill="transparent" stroke="#00a3ff" strokeDasharray="251.2" strokeDashoffset="55" strokeWidth="8" />
                  </svg>
                  <div className="absolute inset-0 flex flex-col items-center justify-center">
                    <span className="text-5xl font-bold">78</span>
                    <span className="font-mono text-xs uppercase tracking-wider text-asm-primary">Fair</span>
                  </div>
                </div>
                <p className="mt-3 text-center text-sm text-asm-muted">Risk posture improved after remediation of critical cloud asset findings.</p>
              </div>
              <div>
                <h4 className="border-b border-asm-outline-variant pb-2 font-mono text-sm uppercase tracking-wider">Top Business Risks</h4>
                <div className="mt-4 space-y-3">
                  {[
                    ["Exposed Database Cluster", "AWS US-East, 3 assets affected", AlertTriangle, "text-asm-error", "border-asm-error/20"],
                    ["Expiring Critical Certificates", "*.corp.internal, expires in 4 days", Shield, "text-amber-300", "border-amber-400/20"],
                    ["Unauthenticated API Endpoint", "api.staging.dev, shadow IT", Database, "text-amber-300", "border-amber-400/20"],
                  ].map(([title, detail, Icon, iconClass, borderClass]) => (
                    <div key={title as string} className={`flex items-start gap-3 rounded-md border ${borderClass as string} bg-asm-surface-container/50 p-3`}>
                      <Icon className={`mt-0.5 h-5 w-5 ${iconClass as string}`} aria-hidden="true" />
                      <div>
                        <div className="text-sm font-semibold">{title as string}</div>
                        <div className="text-xs text-asm-muted">{detail as string}</div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </section>

          <section className="glass-panel rounded-xl p-5">
            <h3 className="mb-5 text-xl font-semibold">Risk Distribution</h3>
            <div className="flex flex-col items-center">
              <div className="relative mb-4 h-40 w-40">
                <svg className="h-full w-full -rotate-90" viewBox="0 0 100 100" aria-hidden="true">
                  <circle cx="50" cy="50" r="30" fill="transparent" stroke="#22c55e" strokeDasharray="188.4" strokeDashoffset="0" strokeWidth="15" />
                  <circle cx="50" cy="50" r="30" fill="transparent" stroke="#eab308" strokeDasharray="188.4" strokeDashoffset="90" strokeWidth="15" />
                  <circle cx="50" cy="50" r="30" fill="transparent" stroke="#f97316" strokeDasharray="188.4" strokeDashoffset="140" strokeWidth="15" />
                  <circle cx="50" cy="50" r="30" fill="transparent" stroke="#ef4444" strokeDasharray="188.4" strokeDashoffset="170" strokeWidth="15" />
                </svg>
                <div className="absolute inset-0 flex items-center justify-center text-2xl font-semibold">156</div>
              </div>
              <div className="grid w-full grid-cols-2 gap-2">
                {["Critical (42)", "High (68)", "Medium (34)", "Low (12)"].map((label) => (
                  <div key={label} className="rounded-md bg-asm-surface-lowest p-2 text-xs text-asm-muted">
                    {label}
                  </div>
                ))}
              </div>
            </div>
          </section>
        </div>

        <div className="mb-6 grid gap-4 lg:grid-cols-2">
          <section className="glass-panel rounded-xl p-5">
            <div className="mb-4 flex items-center justify-between">
              <h3 className="text-xl font-semibold">Attack Surface Overview</h3>
              <Gauge className="h-5 w-5 text-asm-outline" aria-hidden="true" />
            </div>
            <div className="space-y-3">
              {[
                ["Domains & Subdomains", "8,432", "70%", Globe2],
                ["Cloud Assets", "3,105", "45%", Cloud],
                ["Public IPs", "2,140", "30%", Network],
                ["Certificates", "523", "15%", Shield],
              ].map(([label, value, width, Icon]) => (
                <div key={label as string} className="flex items-center justify-between rounded-md border border-transparent p-3 hover:border-asm-outline-variant hover:bg-asm-surface-highest/30">
                  <div className="flex items-center gap-3">
                    <div className="flex h-8 w-8 items-center justify-center rounded-md bg-asm-primary/10 text-asm-primary">
                      <Icon className="h-4 w-4" aria-hidden="true" />
                    </div>
                    <span className="text-sm">{label as string}</span>
                  </div>
                  <div className="flex items-center gap-4">
                    <span className="font-mono text-sm">{value as string}</span>
                    <div className="h-1.5 w-24 rounded-full bg-asm-surface-container">
                      <div className="h-full rounded-full bg-asm-primary" style={{ width: width as string }} />
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </section>

          <section className="glass-panel rounded-xl p-5">
            <div className="mb-4 flex items-center justify-between">
              <h3 className="text-xl font-semibold">Risk Trend Over Time</h3>
              <div className="flex gap-2 text-xs">
                <button className="rounded-md bg-asm-surface-container px-2 py-1 text-asm-muted">7D</button>
                <button className="rounded-md bg-asm-primary px-2 py-1 text-asm-background">30D</button>
                <button className="rounded-md bg-asm-surface-container px-2 py-1 text-asm-muted">90D</button>
              </div>
            </div>
            <div className="relative min-h-56 overflow-hidden rounded-lg border border-asm-outline-variant/30 bg-asm-surface-lowest p-4">
              <div className="absolute bottom-0 left-0 h-1/2 w-full opacity-20 [clip-path:polygon(0_80%,20%_50%,40%_60%,60%_20%,80%_40%,100%_10%,100%_100%,0_100%)] bg-gradient-to-b from-asm-primary to-transparent" />
              <div className="absolute inset-4 flex flex-col justify-between opacity-10">
                {[0, 1, 2, 3].map((line) => (
                  <div key={line} className="border-b border-white" />
                ))}
              </div>
            </div>
          </section>
        </div>

        <HealthStrip />

        <button className="fixed bottom-6 right-6 z-50 flex h-14 w-14 items-center justify-center rounded-full bg-asm-primary text-asm-background shadow-[0_0_24px_rgba(0,163,255,0.35)]">
          <Bot className="h-6 w-6" aria-hidden="true" />
        </button>
      </div>
    </AppShell>
  );
}
