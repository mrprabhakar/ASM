export type DependencyHealth = {
  name: string;
  status: "ok" | "degraded" | "down";
  details?: string | null;
};

export type HealthReport = {
  service: string;
  status: "ok" | "degraded" | "down";
  dependencies: DependencyHealth[];
};

export const apiBaseUrl =
  process.env.API_INTERNAL_BASE_URL ?? process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost/api";
export const assetApiBaseUrl =
  process.env.ASSET_API_INTERNAL_BASE_URL ?? `${process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost/api"}/assets`;

export async function fetchHealth(): Promise<HealthReport> {
  const response = await fetch(`${apiBaseUrl}/v1/health`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error(`Health request failed with status ${response.status}`);
  }
  return response.json();
}

export async function fetchAssetHealth(): Promise<HealthReport> {
  const response = await fetch(`${assetApiBaseUrl}/v1/health`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error(`Asset health request failed with status ${response.status}`);
  }
  return response.json();
}
