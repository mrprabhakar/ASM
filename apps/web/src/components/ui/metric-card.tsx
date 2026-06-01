import type { LucideIcon } from "lucide-react";

type MetricCardProps = {
  label: string;
  value: string;
  delta: string;
  icon: LucideIcon;
  tone?: "primary" | "critical" | "neutral";
};

export function MetricCard({ label, value, delta, icon: Icon, tone = "neutral" }: MetricCardProps) {
  const valueClass = tone === "critical" ? "text-asm-error" : tone === "primary" ? "text-asm-primary" : "text-asm-text";
  return (
    <div className={`glass-panel relative min-h-32 overflow-hidden rounded-lg p-4 ${tone === "critical" ? "border-l-2 border-l-asm-error" : ""}`}>
      <div className="mb-4 flex items-start justify-between gap-3">
        <span className="font-mono text-xs uppercase tracking-wider text-asm-muted">{label}</span>
        <Icon className={`h-4 w-4 ${tone === "critical" ? "text-asm-error" : "text-asm-outline"}`} aria-hidden="true" />
      </div>
      <div className={`text-2xl font-semibold ${valueClass}`}>{value}</div>
      <div className={`mt-1 font-mono text-xs ${tone === "critical" ? "text-asm-error" : "text-asm-muted"}`}>{delta}</div>
      <div className="pointer-events-none absolute bottom-0 left-0 h-8 w-full opacity-20 [clip-path:polygon(0_100%,0_60%,20%_45%,40%_70%,60%_38%,80%_78%,100%_20%,100%_100%)] bg-gradient-to-t from-asm-primary to-transparent" />
    </div>
  );
}
