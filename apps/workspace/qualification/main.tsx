import React from "react";
import { createRoot } from "react-dom/client";
import { identity } from "../src/auth";
import { QualificationPlanFixture } from "./QualificationPlanFixture";
import "../src/style.css";

function hasAuditorRole(value: unknown): boolean {
  if (!value || typeof value !== "object" || !("realm_access" in value)) return false;
  const access = value.realm_access;
  return access !== null && typeof access === "object" && "roles" in access
    && Array.isArray(access.roles) && access.roles.includes("sentinel-auditor");
}

function QualificationPage() {
  const [canReview, setCanReview] = React.useState(false);
  const [ready, setReady] = React.useState(false);

  React.useEffect(() => {
    let active = true;
    void identity.getUser().then(user => {
      if (!active) return;
      setCanReview(Boolean(user && !user.expired && hasAuditorRole(user.profile)));
      setReady(true);
    }).catch(() => { if (active) setReady(true); });
    return () => { active = false; };
  }, []);

  if (!ready) return <main className="main" aria-busy="true">Checking reviewer session…</main>;
  return canReview ? <QualificationPlanFixture canReview />
    : <main className="main"><h1>Qualification fixture</h1><p role="alert">An authenticated auditor session is required.</p></main>;
}

createRoot(document.getElementById("root")!).render(<QualificationPage />);
