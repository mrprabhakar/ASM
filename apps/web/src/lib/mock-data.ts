import type { LucideIcon } from "lucide-react";
import {
  Activity,
  AlertTriangle,
  Boxes,
  Bug,
  Cloud,
  Database,
  FileText,
  Globe2,
  Network,
  Radar,
  Shield,
  ShieldAlert,
  Workflow,
} from "lucide-react";

export type NavItem = {
  label: string;
  href: string;
  icon: LucideIcon;
};

export const navItems: NavItem[] = [
  { label: "Dashboard", href: "/", icon: Boxes },
  { label: "Attack Surface", href: "/assets", icon: Globe2 },
  { label: "Risk Center", href: "/risk", icon: Shield },
  { label: "Threat Intelligence", href: "/threats", icon: Radar },
  { label: "Vulnerability Center", href: "/vulnerabilities", icon: Bug },
  { label: "Attack Graph", href: "/graph", icon: Workflow },
  { label: "Reports", href: "/reports", icon: FileText },
];

export const dashboardKpis = [
  { label: "Total Assets", value: "14.2k", delta: "+3.2%", icon: Database, tone: "primary" },
  { label: "Internet-Facing", value: "2.1k", delta: "Stable", icon: Globe2, tone: "neutral" },
  { label: "Critical Risks", value: "42", delta: "+5", icon: AlertTriangle, tone: "critical" },
  { label: "Open Findings", value: "156", delta: "24 pending", icon: ShieldAlert, tone: "neutral" },
  { label: "Surface Growth", value: "+12%", delta: "vs last month", icon: Activity, tone: "primary" },
  { label: "Risk Score", value: "78/100", delta: "+2 pts", icon: Shield, tone: "primary" },
];

export const assets = [
  {
    id: "api.internal-corp.com",
    name: "api.internal-corp.com",
    type: "Domain",
    risk: 98,
    owner: "DevOps Team",
    ownerInitials: "JD",
    status: "At Risk",
    lastSeen: "2 mins ago",
    tags: ["Prod", "PCI"],
    icon: Globe2,
  },
  {
    id: "192.168.1.45",
    name: "192.168.1.45",
    type: "IP Address",
    risk: 45,
    owner: "NetOps",
    ownerInitials: "NW",
    status: "Healthy",
    lastSeen: "1 hr ago",
    tags: ["Internal"],
    icon: Network,
  },
  {
    id: "aws-s3-backup-bucket",
    name: "aws-s3-backup-bucket",
    type: "Cloud Storage",
    risk: 82,
    owner: "Data Team",
    ownerInitials: "DB",
    status: "At Risk",
    lastSeen: "12 hrs ago",
    tags: ["AWS", "Backups"],
    icon: Cloud,
  },
];
