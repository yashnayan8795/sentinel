import hashlib
import json
from concurrent.futures import ThreadPoolExecutor

import pytest

from proofs import (
    DurableWorkflow,
    EvidenceRef,
    EvaluatorLabel,
    FrozenResearchArtifactReader,
    InvestigatorCase,
    LocalRegProof,
    OperationalArtifactReader,
    ResearchFixture,
    RegEvidence,
    RegExperience,
    ScopedPrincipal,
    ScopedSignal,
    ScopedSignalAdapter,
    SignalQuery,
    ScopedArtifactStore,
    SimulatedExecutor,
    authorize_fixture,
    replay_case,
)


def make_ref(digest: str = "") -> EvidenceRef:
    return EvidenceRef("e-01", "app-a", "env-a", "arch-1", "t0", "t1", "synthetic", digest, "case.json", "fixture:v1", "complete")


def test_content_address_scope_and_tamper_detection(tmp_path):
    store = ScopedArtifactStore(tmp_path / "artifacts")
    payload = b'{"observed":{"errors":3}}'
    ref = store.put(payload, make_ref(), frozen=True)
    assert ref.digest == hashlib.sha256(payload).hexdigest()
    operational = OperationalArtifactReader(store)
    research = FrozenResearchArtifactReader(store)
    with pytest.raises(FileNotFoundError):
        operational.read(ref, application_id="app-a", environment_id="env-a")
    assert research.read(ref, application_id="app-a", environment_id="env-a", role="evaluator") == payload
    with pytest.raises(PermissionError, match="evaluator-protected"):
        research.read(ref, application_id="app-a", environment_id="env-a", role="investigator")
    with pytest.raises(PermissionError):
        research.read(ref, application_id="app-b", environment_id="env-a", role="evaluator")
    (tmp_path / "artifacts" / "frozen-research" / ref.digest / ref.evidence_id / "payload").write_bytes(b"changed")
    with pytest.raises(ValueError, match="checksum"):
        research.read(ref, application_id="app-a", environment_id="env-a", role="evaluator")


def test_missing_artifact_and_path_traversal_rejected(tmp_path):
    store = ScopedArtifactStore(tmp_path / "store")
    with pytest.raises(ValueError, match="single path"):
        store.put(b"x", EvidenceRef("e", "a", "e", "v", "0", "1", "synthetic", "", "../x", "fixture", "partial"))
    with pytest.raises(FileNotFoundError):
        OperationalArtifactReader(store).read(make_ref("f" * 64), application_id="app-a", environment_id="env-a")


def test_forged_metadata_and_invalid_identifier_are_rejected(tmp_path):
    store = ScopedArtifactStore(tmp_path / "store")
    payload = b"trusted"
    ref = store.put(payload, make_ref())
    forged = EvidenceRef(**{**ref.__dict__, "application_id": "app-b"})
    with pytest.raises(PermissionError, match="metadata mismatch"):
        OperationalArtifactReader(store).read(forged, application_id="app-b", environment_id="env-a")
    forged_digest = EvidenceRef(**{**ref.__dict__, "digest": "../" + "a" * 61})
    with pytest.raises(ValueError, match="invalid evidence reference"):
        OperationalArtifactReader(store).read(forged_digest, application_id="app-a", environment_id="env-a")
    invalid = EvidenceRef("../escape", "app-a", "env-a", "arch-1", "t0", "t1", "synthetic", "", "case.json", "fixture", "complete")
    with pytest.raises(ValueError, match="identifier"):
        store.put(payload, invalid)


def test_frozen_evidence_rejects_metadata_rebinding_and_allows_exact_repeat(tmp_path):
    store = ScopedArtifactStore(tmp_path / "store")
    payload = b"frozen"
    original = store.put(payload, make_ref(), frozen=True)
    assert store.put(payload, original, frozen=True) == original
    rebound = EvidenceRef(**{**original.__dict__, "application_id": "app-b"})
    with pytest.raises(FileExistsError, match="different content or metadata"):
        store.put(payload, rebound, frozen=True)


def test_conflicting_concurrent_workflow_results_accept_only_one(tmp_path):
    workflow = DurableWorkflow(tmp_path / "workflow.sqlite")
    workflow.submit("op-result-race")
    fence = workflow.lease("op-result-race")

    def record(result: str) -> str:
        try:
            return workflow.record_result("op-result-race", fence, result)
        except PermissionError:
            return "REJECTED"

    with ThreadPoolExecutor(max_workers=2) as pool:
        outcomes = list(pool.map(record, ("SIMULATED_COMPLETE", "UNKNOWN_EXTERNAL_OUTCOME")))
    assert sum(outcome != "REJECTED" for outcome in outcomes) == 1
    assert workflow.submit("op-result-race")["state"] in {"COMPLETED", "RECONCILE"}


def test_research_and_operational_reads_do_not_cross_areas(tmp_path):
    store = ScopedArtifactStore(tmp_path / "store")
    operational_ref = store.put(b"ops", make_ref(""))
    research_ref = store.put(b"research", make_ref(""), frozen=True)
    operational = OperationalArtifactReader(store)
    research = FrozenResearchArtifactReader(store)
    assert operational.read(operational_ref, application_id="app-a", environment_id="env-a") == b"ops"
    assert research.read(research_ref, application_id="app-a", environment_id="env-a", role="evaluator") == b"research"
    with pytest.raises(FileNotFoundError):
        operational.read(research_ref, application_id="app-a", environment_id="env-a")
    with pytest.raises(FileNotFoundError):
        research.read(operational_ref, application_id="app-a", environment_id="env-a", role="evaluator")


def test_frozen_replay_is_repeatable_and_uses_same_evidence(tmp_path):
    store = ScopedArtifactStore(tmp_path / "artifacts")
    payload = json.dumps({"observed": {"errors": 7, "latency_ms": 140}}, sort_keys=True).encode()
    ref = store.put(payload, make_ref(), frozen=True)
    evidence = FrozenResearchArtifactReader(store).read(
        ref, application_id="app-a", environment_id="env-a", role="evaluator"
    )
    args = {"baseline": {"errors": 2, "latency_ms": 100}, "query_window": "t0/t1"}
    first = replay_case(evidence, **args)
    second = replay_case(evidence, **args)
    assert first == second
    assert first["delta"] == {"errors": 5, "latency_ms": 40}


def test_workflow_idempotency_fence_retry_and_unknown_reconciliation(tmp_path):
    workflow = DurableWorkflow(tmp_path / "workflow.sqlite")
    first = workflow.submit("op-1")
    duplicate = workflow.submit("op-1")
    assert first == duplicate
    fence1 = workflow.lease("op-1")
    assert workflow.record_result("op-1", fence1, "RETRYABLE_FAILURE") == "RETRY"
    fence2 = workflow.lease("op-1")
    assert fence2 > fence1
    with pytest.raises(PermissionError, match="stale"):
        workflow.record_result("op-1", fence1, "SIMULATED_COMPLETE")
    assert workflow.record_result("op-1", fence2, "UNKNOWN_EXTERNAL_OUTCOME") == "RECONCILE"
    recovered = DurableWorkflow(tmp_path / "workflow.sqlite")
    assert recovered.submit("op-1")["outcome"] == "UNKNOWN_EXTERNAL_OUTCOME"


def test_duplicate_and_concurrent_lease_acquisition_are_rejected(tmp_path):
    workflow = DurableWorkflow(tmp_path / "workflow.sqlite")
    workflow.submit("op-concurrent")

    def acquire() -> int | str:
        try:
            return workflow.lease("op-concurrent")
        except RuntimeError:
            return "rejected"

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: acquire(), range(2)))
    assert sum(isinstance(result, int) for result in results) == 1
    assert results.count("rejected") == 1
    with pytest.raises(RuntimeError, match="not leaseable"):
        workflow.lease("op-concurrent")


def test_retry_exhaustion_and_recovery_fencing(tmp_path):
    path = tmp_path / "workflow.sqlite"
    workflow = DurableWorkflow(path)
    workflow.submit("op-retry")
    fences = []
    for attempt in range(4):
        restarted = DurableWorkflow(path)
        fence = restarted.lease("op-retry")
        fences.append(fence)
        state = restarted.record_result("op-retry", fence, "RETRYABLE_FAILURE")
        assert state == ("FAILED" if attempt == 3 else "RETRY")
    assert fences == sorted(set(fences))
    with pytest.raises(RuntimeError, match="not leaseable"):
        workflow.lease("op-retry")


def test_executor_is_simulated_and_enforces_action_allowlist():
    executor = SimulatedExecutor()
    assert executor.execute(action="read_fixture", approved_actions={"read_fixture"}) == "SIMULATED_COMPLETE"
    with pytest.raises(PermissionError):
        executor.execute(action="inject_fault", approved_actions={"read_fixture"})


def test_investigator_view_has_no_ground_truth_and_scoring_is_separate():
    fixture = ResearchFixture(
        {"case-opaque-7": InvestigatorCase("case-opaque-7", {"errors": 9}, ("e-01",))},
        {"case-opaque-7": EvaluatorLabel("case-opaque-7", "cause-a")},
        {"version": "v1", "partition": "synthetic"},
    )
    case = fixture.investigator_case("case-opaque-7", role="investigator")
    assert "cause-a" not in repr(case)
    with pytest.raises(PermissionError):
        fixture.investigator_case("case-opaque-7", role="agent")
    with pytest.raises(PermissionError):
        fixture.score("case-opaque-7", "cause-a", role="investigator")
    assert fixture.score("case-opaque-7", "cause-a", role="evaluator") is True
    assert len(fixture.config_digest) == 64


def test_typed_reg_persistence_and_scope_filter(tmp_path):
    reg = LocalRegProof(tmp_path / "reg.sqlite")
    evidence = RegEvidence("ev-1", "a" * 64, "fixture:synthetic-v1")
    reg.put(RegExperience("exp-1", "app-a", "env-a", "arch-1", "stable summary", (evidence,)))
    found = reg.find(application_id="app-a", environment_id="env-a")
    assert len(found) == 1 and found[0].evidence == (evidence,)
    assert reg.find(application_id="app-b", environment_id="env-a") == ()
    with pytest.raises(ValueError, match="digest"):
        reg.put(RegExperience("exp-2", "app-a", "env-a", "arch-1", "bad digest", (RegEvidence("ev-2", "z" * 64, "fixture"),)))


def test_fixture_identity_policy_enforces_role_and_application_scope():
    principal = ScopedPrincipal("synthetic-user", "investigator", "app-a", "env-a")
    authorize_fixture(principal, application_id="app-a", environment_id="env-a", action="investigate")
    with pytest.raises(PermissionError, match="scope"):
        authorize_fixture(principal, application_id="app-b", environment_id="env-a", action="investigate")
    with pytest.raises(PermissionError, match="role"):
        authorize_fixture(principal, application_id="app-a", environment_id="env-a", action="score")


def test_bounded_observability_fixture_filters_scope_window_and_missing_signals():
    adapter = ScopedSignalAdapter((
        ScopedSignal("s2", "app-a", "env-a", "2026-01-01T00:00:02+00:00", "metric", "p95=20"),
        ScopedSignal("s1", "app-a", "env-a", "2026-01-01T00:00:01+00:00", "metric", "p95=10"),
        ScopedSignal("foreign", "app-b", "env-a", "2026-01-01T00:00:01+00:00", "log", "foreign"),
        ScopedSignal("late", "app-a", "env-a", "2026-01-01T00:00:09+00:00", "trace", "late"),
    ))
    result = adapter.query(SignalQuery("app-a", "env-a", "2026-01-01T00:00:00+00:00",
                                       "2026-01-01T00:00:03+00:00", ("metric", "log", "trace")))
    assert [signal.signal_id for signal in result["signals"]] == ["s1", "s2"]
    assert result["missing"] == ("log", "trace")
    with pytest.raises(ValueError, match="reversed"):
        adapter.query(SignalQuery("app-a", "env-a", "2026-01-01T00:00:03+00:00",
                                  "2026-01-01T00:00:00+00:00", ("metric",)))


def test_signal_order_uses_normalized_instants_for_mixed_offsets():
    adapter = ScopedSignalAdapter((
        ScopedSignal("later", "app-a", "env-a", "2026-01-01T02:00:00+02:00", "metric", "later"),
        ScopedSignal("earlier", "app-a", "env-a", "2026-01-01T00:30:00+00:00", "metric", "earlier"),
    ))
    result = adapter.query(SignalQuery("app-a", "env-a", "2026-01-01T00:00:00+00:00",
                                       "2026-01-01T01:00:00+00:00", ("metric",)))
    assert [signal.signal_id for signal in result["signals"]] == ["later", "earlier"]
