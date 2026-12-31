import { useEffect, useState } from "react";
import type { AuditEntryV1, OperationViewV1 } from "./contracts";
import { sentinelApi } from "./api";
import { completeSignInCallback, identity, signIn, signOut, type User } from "./auth";
import { QualificationPlanFixture } from "./QualificationPlanFixture";

type ServiceState = "loading" | "ready" | "unavailable";

function permittedScopes(user: User): string[] {
  const scopes = tokenClaims(user).sentinel_scopes;
  return Array.isArray(scopes) ? scopes.filter((scope): scope is string => typeof scope === "string") : [];
}

function hasRole(user: User, role: string): boolean {
  const realmAccess = tokenClaims(user).realm_access;
  return realmAccess !== null && typeof realmAccess === "object" && "roles" in realmAccess
    && Array.isArray(realmAccess.roles) && realmAccess.roles.includes(role);
}

function tokenClaims(user: User): Record<string, unknown> {
  try {
    const segment = user.access_token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/");
    const padded = segment.padEnd(Math.ceil(segment.length / 4) * 4, "=");
    const claims: unknown = JSON.parse(window.atob(padded));
    return claims !== null && typeof claims === "object" ? claims as Record<string, unknown> : {};
  } catch { return {}; }
}

export function App() {
  const [user, setUser] = useState<User | null>(null);
  const [serviceState, setServiceState] = useState<ServiceState>("loading");
  const [operations, setOperations] = useState<OperationViewV1[]>([]);
  const [auditEntries, setAuditEntries] = useState<AuditEntryV1[]>([]);
  const [operationError, setOperationError] = useState<string | null>(null);
  const [authError, setAuthError] = useState<string | null>(null);
  const [authReady, setAuthReady] = useState(false);
  const [submitState, setSubmitState] = useState<"idle" | "submitting">("idle");

  useEffect(() => {
    let active = true;
    const initialize = async () => {
      try {
        const current = window.location.pathname === "/auth/callback"
          ? await completeSignInCallback()
          : await identity.getUser();
        if (active) {
          if (current && !current.expired) {
            setOperations([]);
            setAuditEntries([]);
            setOperationError(null);
            setAuthError(null);
          }
          setUser(current && !current.expired ? current : null);
          if (current?.expired) setAuthError("Your session expired. Sign in again to continue.");
        }
      } catch (error) {
        console.error("SENTINEL authentication initialization failed:", error instanceof Error ? error.name : "unknown error");
        if (active) {
          setUser(null);
          setAuthError("Sign-in could not be completed. Try again.");
        }
      } finally {
        if (window.location.pathname === "/auth/callback") {
          window.history.replaceState({}, document.title, "/");
        }
        if (active) setAuthReady(true);
      }
    };
    void initialize();
    return () => { active = false; };
  }, []);

  useEffect(() => {
    if (!user?.access_token) return;
    let active = true;
    let controller: AbortController | undefined;
    let timer: ReturnType<typeof setTimeout> | undefined;
    void sentinelApi.health().then(() => { if (active) setServiceState("ready"); }, () => { if (active) setServiceState("unavailable"); });
    const refresh = async () => {
      controller = new AbortController();
      try {
        const result = await sentinelApi.operations(user.access_token, controller.signal);
        if (active) { setOperations(result.items); setOperationError(null); }
      } catch (error) {
        if (!active || controller.signal.aborted) return;
        if (error instanceof Error && "status" in error && error.status === 401) {
          setAuthError("Your session expired. Sign in again to continue.");
          void identity.removeUser().catch(() => undefined).finally(() => setUser(null));
        } else if (error instanceof Error && "status" in error && error.status === 403) {
          setOperationError("Your account does not have permission to view operations.");
        } else {
          setOperationError("Operation status is temporarily unavailable.");
        }
      }
      if (active) timer = setTimeout(() => { void refresh(); }, 10_000);
    };
    void refresh();
    return () => { active = false; controller?.abort(); if (timer) clearTimeout(timer); };
  }, [user]);

  useEffect(() => {
    if (!user) return;
    const expiresAt = user.expires_at;
    if (typeof expiresAt !== "number") return;
    const delay = Math.max(0, expiresAt * 1000 - Date.now());
    const timer = setTimeout(() => {
      setAuthError("Your session expired. Sign in again to continue.");
      setOperations([]);
      setAuditEntries([]);
      void identity.removeUser().catch(() => undefined).finally(() => setUser(null));
    }, delay);
    return () => clearTimeout(timer);
  }, [user]);

  useEffect(() => {
    if (!user || !hasRole(user, "sentinel-auditor")) return;
    const controller = new AbortController();
    void sentinelApi.audit(user.access_token, controller.signal).then(setAuditEntries, () => {
      if (!controller.signal.aborted) setOperationError("Audit records are temporarily unavailable.");
    });
    return () => controller.abort();
  }, [user]);

  const submitPlatformCheck = async () => {
    if (!user || scopes.length === 0) return;
    const [applicationId, environmentId] = scopes[0].split(":", 2);
    if (!applicationId || !environmentId) return;
    setSubmitState("submitting");
    try {
      await sentinelApi.submitOperation(user.access_token, {
        operationType: "platform-check", target: "control-plane",
        applicationId, environmentId,
      });
      const latest = await sentinelApi.operations(user.access_token);
      setOperations(latest.items);
      setOperationError(null);
    } catch (error) {
      if (error instanceof Error && "status" in error && error.status === 403) setOperationError("Your role or scope does not permit this operation.");
      else if (error instanceof Error && "status" in error && error.status === 401) {
        setAuthError("Your session expired. Sign in again to continue.");
        void identity.removeUser().catch(() => undefined).finally(() => setUser(null));
      } else setOperationError("The operation request could not be completed.");
    } finally { setSubmitState("idle"); }
  };

  const scopes = user ? permittedScopes(user) : [];
  return <div className="shell">
    <aside className="rail"><div className="mark">S</div><span className="rail-label">SENTINEL</span><nav aria-label="Primary navigation"><a className="active" href="#overview">Overview</a><a href="#operations">Operations</a><a href="#evidence" aria-disabled="true">Evidence</a></nav></aside>
    <main className="main" id="overview">
      <header><div><p className="eyebrow">ENGINEERING WORKSPACE</p><h1>Platform overview</h1></div><div className="identity"><span className={`led ${serviceState}`} />{serviceState === "loading" ? "Checking services" : serviceState === "ready" ? "Control plane available" : "Control plane unavailable"}</div></header>
      {!authReady ? <section className="welcome" aria-busy="true"><p>Checking your session…</p></section> : !user ? <section className="welcome"><div><p className="eyebrow">AUTHENTICATION REQUIRED</p><h2>Sign in to your engineering workspace.</h2><p>Access is verified by the configured SENTINEL identity provider.</p>{authError && <p role="alert">{authError}</p>}<button type="button" onClick={() => { setAuthError(null); void signIn(); }}>Sign in</button></div></section> : <>
        <section className="welcome"><div><p className="eyebrow">PHASE 1 · FOUNDATION</p><h2>Reliability work, with clear boundaries.</h2><p>Review persisted operation status within your authorized application and environment scopes.</p></div><div className="account"><span>{user.profile.preferred_username ?? user.profile.sub}</span><button type="button" onClick={() => void signOut()}>Sign out</button></div></section>
        <section className="cards" aria-label="Service status"><article><p className="eyebrow">CONTROL PLANE</p><h3>{serviceState === "loading" ? "Loading" : serviceState === "ready" ? "Ready" : "Unavailable"}</h3><p>Versioned API · health probe</p></article><article><p className="eyebrow">AUTHORIZED SCOPES</p><h3>{scopes.length}</h3><p>{scopes.length ? scopes.join(", ") : "No application and environment scopes were granted."}</p></article><article><p className="eyebrow">INTELLIGENCE RUNTIME</p><h3>Bounded interface</h3><p>Inference remains disabled by default.</p></article></section>
        <section className="operations" id="operations" aria-labelledby="operations-title"><div className="section-heading"><div><p className="eyebrow">DURABLE WORK</p><h2 id="operations-title">Operations</h2></div>{hasRole(user, "sentinel-operator") && <button type="button" disabled={submitState === "submitting" || scopes.length === 0} onClick={() => void submitPlatformCheck()}>{submitState === "submitting" ? "Submitting…" : "Queue platform check"}</button>}<span>{operations.length} records</span></div>
          {operationError ? <p role="alert">{operationError}</p> : operations.length === 0 ? <p className="empty">No persisted operations are available in your authorized scopes.</p> : <div className="table-wrap"><table><thead><tr><th>Operation</th><th>Target</th><th>Scope</th><th>Status</th><th>Attempts</th><th>Updated</th></tr></thead><tbody>{operations.map(operation => <tr key={operation.operationId}><td><code data-testid="operation-id">{operation.operationId}</code><small>{operation.operationType}</small></td><td>{operation.target}</td><td>{operation.applicationId} / {operation.environmentId}</td><td><span className="status">{operation.state}</span></td><td>{operation.attemptCount}</td><td>{new Date(operation.updatedAt).toLocaleString()}</td></tr>)}</tbody></table></div>}
        </section>
        {hasRole(user, "sentinel-auditor") && <section className="operations" id="evidence" aria-labelledby="audit-title"><div className="section-heading"><div><p className="eyebrow">GOVERNANCE</p><h2 id="audit-title">Audit events</h2></div><span>{auditEntries.length} records</span></div>{auditEntries.length === 0 ? <p className="empty">No audit events are available in your authorized scopes.</p> : <div className="table-wrap"><table><thead><tr><th>When</th><th>Actor</th><th>Action</th><th>Decision</th><th>Outcome</th><th>Correlation</th></tr></thead><tbody>{auditEntries.map(entry => <tr key={entry.eventId}><td>{new Date(entry.occurredAt).toLocaleString()}</td><td>{entry.actorId}</td><td>{entry.requestedAction}</td><td>{entry.authorizationDecision}</td><td>{entry.outcomeCode ?? "—"}</td><td><code>{entry.correlationId}</code></td></tr>)}</tbody></table></div>}</section>}
        <QualificationPlanFixture canReview={hasRole(user, "sentinel-auditor")} />
      </>}
      {serviceState === "unavailable" && <p role="alert">The control plane could not be reached. Retry after service readiness is restored.</p>}
      <footer>Local-first foundation <span>·</span> Safety-sensitive actions are not available</footer>
    </main>
  </div>;
}
