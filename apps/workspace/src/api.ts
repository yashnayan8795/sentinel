import type { ApiErrorV1, AuditEntryV1, DiagnosticRequestV1, DiagnosticResponseV1, HealthResponseV1, OperationListV1, OperationViewV1, SubmitOperationV1 } from "./contracts";

export class ApiFailure extends Error {
  constructor(readonly status: number, readonly code: string) {
    super("The requested operation could not be completed.");
  }
}

async function request<T>(path: string, accessToken?: string, init?: RequestInit): Promise<T> {
  const headers = new Headers(init?.headers);
  if (accessToken) headers.set("Authorization", `Bearer ${accessToken}`);
  const response = await fetch(path, { ...init, headers });
  if (!response.ok) {
    let code = "REQUEST_FAILED";
    try { code = ((await response.json()) as ApiErrorV1).code || code; } catch { /* bounded public fallback */ }
    throw new ApiFailure(response.status, code);
  }
  return (await response.json()) as T;
}

export const sentinelApi = {
  health: () => request<HealthResponseV1>("/api/v1/health/live"),
  operations: (accessToken: string, signal?: AbortSignal) => request<OperationListV1>("/api/v1/operations", accessToken, { signal }),
  audit: (accessToken: string, signal?: AbortSignal) => request<AuditEntryV1[]>("/api/v1/audit", accessToken, { signal }),
  submitOperation: (accessToken: string, body: SubmitOperationV1) => request<OperationViewV1>("/api/v1/operations", accessToken, {
    method: "POST",
    headers: { "Content-Type": "application/json", "Idempotency-Key": crypto.randomUUID() },
    body: JSON.stringify(body),
  }),
  diagnose: (body: DiagnosticRequestV1, correlationId: string, accessToken?: string) => request<DiagnosticResponseV1>("/api/v1/diagnostics", accessToken, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-Correlation-ID": correlationId },
    body: JSON.stringify({ apiVersion: "v1", ...body }),
  }),
};
