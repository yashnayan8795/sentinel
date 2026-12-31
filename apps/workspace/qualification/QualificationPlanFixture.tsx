import { useState } from "react";

/** Synthetic review fixture only. It creates no grant and cannot execute an operation. */
export function QualificationPlanFixture({ canReview }: { canReview: boolean }) {
  const [revision, setRevision] = useState(1);
  const [summary, setSummary] = useState("Inspect a bounded synthetic platform-check plan.");
  const [decision, setDecision] = useState<"APPROVED" | "REJECTED" | null>(null);
  const revisionId = `plan-fixture-001-r${revision}`;

  return <main className="main"><section className="operations" aria-labelledby="qualification-plan-title" data-testid="qualification-plan-fixture">
    <div className="section-heading"><div><p className="eyebrow">QUALIFICATION FIXTURE · NO EXECUTION</p><h1 id="qualification-plan-title">Plan review</h1></div></div>
    <p>Exact plan revision: <code data-testid="plan-revision">{revisionId}</code></p>
    <label>Plan summary <input aria-label="Plan summary" value={summary} onChange={event => {
      setSummary(event.target.value);
      setRevision(value => value + 1);
      setDecision(null);
    }} /></label>
    <p>Target: control-plane · Environment: synthetic-fixture · Limits: read-only platform check</p>
    {decision && <p role="status">Fixture decision: {decision} for {revisionId}. No authorization grant was created.</p>}
    {canReview ? <div>
      <button type="button" onClick={() => setDecision("APPROVED")}>Approve fixture revision</button>{" "}
      <button type="button" onClick={() => setDecision("REJECTED")}>Reject fixture revision</button>
    </div> : <p>Review decisions are available to authorized auditors only.</p>}
    <p>Editing the plan creates a new visible revision and clears any prior fixture decision; a new grant would be required.</p>
  </section></main>;
}
