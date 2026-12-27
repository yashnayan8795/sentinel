import { useEffect, useState } from "react";

type ApiState =
  | { kind: "loading" }
  | { kind: "success"; status: string; summary: string }
  | { kind: "error"; message: string };

export function App() {
  const [state, setState] = useState<ApiState>({ kind: "loading" });

  useEffect(() => {
    const controller = new AbortController();
    const timeout = window.setTimeout(() => controller.abort(), 3000);
    fetch("/actuator/health", { signal: controller.signal })
      .then(async (response) => {
        if (!response.ok) throw new Error(`Health endpoint returned ${response.status}`);
        const payload: unknown = await response.json();
        if (
          typeof payload !== "object" ||
          payload === null ||
          !("status" in payload) ||
          typeof payload.status !== "string"
        ) throw new Error("Health response did not match the expected contract");
        setState({ kind: "success", status: payload.status, summary: "Java API responded" });
      })
      .catch(() => setState({ kind: "error", message: "Qualification API is unavailable or returned an invalid response." }))
      .finally(() => window.clearTimeout(timeout));
    return () => {
      window.clearTimeout(timeout);
      controller.abort();
    };
  }, []);

  if (state.kind === "loading") return <main><h1>M0.3 API proof</h1><p role="status">Loading API status…</p></main>;
  if (state.kind === "error") return <main><h1>M0.3 API proof</h1><p role="alert">{state.message}</p></main>;
  return <main><h1>M0.3 API proof</h1><p role="status">{state.summary}: {state.status}</p></main>;
}
