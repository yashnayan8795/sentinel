import React from "react";
import { createRoot } from "react-dom/client";
import { identity } from "../src/auth";
import { QualificationPlanFixture } from "./QualificationPlanFixture";
import "../src/style.css";

function hasAuditorRole(accessToken: string): boolean {
  try {
    const segment = accessToken.split(".")[1].replace(/-/g, "+").replace(/_/g, "/");
    const claims: unknown = JSON.parse(window.atob(segment.padEnd(Math.ceil(segment.length / 4) * 4, "=")));
    if (!claims || typeof claims !== "object" || !("realm_access" in claims)) return false;
    const access = claims.realm_access;
    return access !== null && typeof access === "object" && "roles" in access
      && Array.isArray(access.roles) && access.roles.includes("sentinel-auditor");
  } catch { return false; }
}

function QualificationPage() {
  const [canReview, setCanReview] = React.useState(false);
  const [ready, setReady] = React.useState(false);

  React.useEffect(() => {
    let active = true;
    void identity.getUser().then(user => {
      if (!active) return;
      setCanReview(Boolean(user && !user.expired && hasAuditorRole(user.access_token)));
      setReady(true);
    }).catch(() => { if (active) setReady(true); });
    return () => { active = false; };
  }, []);

  if (!ready) return <main className="main" aria-busy="true">Checking reviewer session…</main>;
  return canReview ? <QualificationPlanFixture canReview />
    : <main className="main"><h1>Qualification fixture</h1><p role="alert">An authenticated auditor session is required.</p></main>;
}

createRoot(document.getElementById("root")!).render(<QualificationPage />);
