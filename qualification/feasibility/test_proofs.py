import hashlib
import json

import pytest

from proofs import (
    DurableWorkflow,
    EvidenceRef,
    EvaluatorLabel,
    InvestigatorCase,
    ResearchFixture,
    ScopedArtifactStore,
    SimulatedExecutor,
    replay_case,
)


def make_ref(digest: str = "") -> EvidenceRef:
    return EvidenceRef("e-01", "app-a", "env-a", "arch-1", "t0", "t1", "synthetic", digest, "case.json", "fixture:v1", "complete")


def test_content_address_scope_and_tamper_detection(tmp_path):
    store = ScopedArtifactStore(tmp_path / "artifacts")
    payload = b'{"observed":{"errors":3}}'
    ref = store.put(payload, make_ref(), frozen=True)
    assert ref.digest == hashlib.sha256(payload).hexdigest()
    assert store.read(ref, application_id="app-a", environment_id="env-a") == payload
    with pytest.raises(PermissionError):
        store.read(ref, application_id="app-b", environment_id="env-a")
    (tmp_path / "artifacts" / "frozen-research" / ref.digest).write_bytes(b"changed")
    with pytest.raises(ValueError, match="checksum"):
        store.read(ref, application_id="app-a", environment_id="env-a")


def test_missing_artifact_and_path_traversal_rejected(tmp_path):
    store = ScopedArtifactStore(tmp_path / "store")
    with pytest.raises(ValueError, match="single path"):
        store.put(b"x", EvidenceRef("e", "a", "e", "v", "0", "1", "synthetic", "", "../x", "fixture", "partial"))
    with pytest.raises(FileNotFoundError):
        store.read(make_ref("f" * 64), application_id="app-a", environment_id="env-a")


def test_frozen_replay_is_repeatable_and_uses_same_evidence(tmp_path):
    store = ScopedArtifactStore(tmp_path / "artifacts")
    payload = json.dumps({"observed": {"errors": 7, "latency_ms": 140}}, sort_keys=True).encode()
    ref = store.put(payload, make_ref(), frozen=True)
    evidence = store.read(ref, application_id="app-a", environment_id="env-a")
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
