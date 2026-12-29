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
    async function loadBrowserJourney() {
      try {
        const health = await fetch("/actuator/health", { signal: controller.signal });
        if (!health.ok) throw new Error("Health request failed");
        const healthPayload: unknown = await health.json();
        if (typeof healthPayload !== "object" || healthPayload === null ||
          !("status" in healthPayload) || healthPayload.status !== "UP") {
          throw new Error("Health response did not match the expected contract");
        }
        const bridge = await fetch("/api/v1/bridge", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ summary: "synthetic browser integration check" }),
          signal: controller.signal,
        });
        if (!bridge.ok) throw new Error("Bridge request failed");
        const bridgePayload: unknown = await bridge.json();
        if (typeof bridgePayload !== "object" || bridgePayload === null ||
          !("status" in bridgePayload) || bridgePayload.status !== "stubbed" ||
          !("summary" in bridgePayload) || bridgePayload.summary !== "synthetic browser integration check") {
          throw new Error("Bridge response did not match the expected contract");
        }
        setState({ kind: "success", status: "UP", summary: "Browser → Java → Python responded" });
      } catch {
        setState({ kind: "error", message: "Qualification API is unavailable or returned an invalid response." });
      } finally {
        window.clearTimeout(timeout);
      }
    }
    void loadBrowserJourney();
    return () => {
      window.clearTimeout(timeout);
      controller.abort();
    };
  }, []);

  if (state.kind === "loading") return <main><h1>M0.3 API proof</h1><p role="status">Loading API status…</p></main>;
  if (state.kind === "error") return <main><h1>M0.3 API proof</h1><p role="alert">{state.message}</p></main>;
  return <main><h1>M0.3 API proof</h1><p role="status">{state.summary}: {state.status}</p></main>;
}
