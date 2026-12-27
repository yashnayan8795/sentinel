"""Synthetic M0.4 feasibility helpers; no production adapters or live actions."""

from __future__ import annotations

from dataclasses import dataclass
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import sqlite3
from typing import Iterator, Literal


@dataclass(frozen=True)
class EvidenceRef:
    evidence_id: str
    application_id: str
    environment_id: str
    architecture_version: str
    interval_start: str
    interval_end: str
    source_type: str
    digest: str
    artifact_name: str
    provenance: str
    completeness: Literal["complete", "partial"]


class ScopedArtifactStore:
    def __init__(self, root: Path):
        self.root = root
        (root / "operational").mkdir(parents=True, exist_ok=True)
        (root / "frozen-research").mkdir(parents=True, exist_ok=True)

    def put(self, payload: bytes, ref: EvidenceRef, *, frozen: bool = False) -> EvidenceRef:
        digest = hashlib.sha256(payload).hexdigest()
        if ref.digest and ref.digest != digest:
            raise ValueError("evidence digest does not match content")
        if Path(ref.artifact_name).name != ref.artifact_name:
            raise ValueError("artifact name must be a single path component")
        area = "frozen-research" if frozen else "operational"
        target = self.root / area / digest
        target.write_bytes(payload)
        return EvidenceRef(**{**ref.__dict__, "digest": digest})

    def read(self, ref: EvidenceRef, *, application_id: str, environment_id: str) -> bytes:
        if ref.application_id != application_id or ref.environment_id != environment_id:
            raise PermissionError("evidence scope mismatch")
        for area in ("operational", "frozen-research"):
            target = self.root / area / ref.digest
            if target.is_file():
                payload = target.read_bytes()
                if hashlib.sha256(payload).hexdigest() != ref.digest:
                    raise ValueError("evidence checksum mismatch")
                return payload
        raise FileNotFoundError("evidence artifact missing")


def replay_case(evidence: bytes, *, baseline: dict[str, int], query_window: str) -> dict[str, object]:
    """Small deterministic replay stand-in, not a telemetry backend proof."""
    parsed = json.loads(evidence)
    observed = parsed["observed"]
    delta = {key: int(observed[key]) - int(baseline[key]) for key in sorted(baseline)}
    return {"query_window": query_window, "delta": delta, "evidence_sha256": hashlib.sha256(evidence).hexdigest()}


class DurableWorkflow:
    """SQLite state proof. Its executor is a return-value-only simulator."""

    def __init__(self, db_path: Path):
        self.db_path = db_path
        with self._transaction() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS operations (
                operation_id TEXT PRIMARY KEY,
                state TEXT NOT NULL,
                attempts INTEGER NOT NULL,
                fence INTEGER NOT NULL,
                outcome TEXT NOT NULL
            )""")

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.db_path, timeout=2)
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA busy_timeout=2000")
        return db

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        db = self._connect()
        try:
            with db:
                yield db
        finally:
            db.close()

    def submit(self, operation_id: str) -> dict[str, object]:
        if not operation_id or len(operation_id) > 100:
            raise ValueError("invalid operation identity")
        with self._transaction() as db:
            db.execute("INSERT OR IGNORE INTO operations VALUES (?, 'PENDING', 0, 0, 'NONE')", (operation_id,))
            row = db.execute("SELECT operation_id,state,attempts,fence,outcome FROM operations WHERE operation_id=?", (operation_id,)).fetchone()
        return dict(zip(("operation_id", "state", "attempts", "fence", "outcome"), row))

    def lease(self, operation_id: str) -> int:
        with self._transaction() as db:
            db.execute("UPDATE operations SET state='LEASED', fence=fence+1 WHERE operation_id=? AND state IN ('PENDING','RETRY')", (operation_id,))
            row = db.execute("SELECT state,fence FROM operations WHERE operation_id=?", (operation_id,)).fetchone()
            if row is None or row[0] != "LEASED":
                raise RuntimeError("operation is not leaseable")
            return int(row[1])

    def record_result(self, operation_id: str, fence: int, result: str) -> str:
        if result not in {"SIMULATED_COMPLETE", "UNKNOWN_EXTERNAL_OUTCOME", "RETRYABLE_FAILURE"}:
            raise ValueError("unsupported simulated result")
        with self._transaction() as db:
            current = db.execute("SELECT fence,state,attempts FROM operations WHERE operation_id=?", (operation_id,)).fetchone()
            if current is None or current[0] != fence or current[1] != "LEASED":
                raise PermissionError("stale worker fence")
            attempts = current[2] + (1 if result == "RETRYABLE_FAILURE" else 0)
            if attempts > 3:
                db.execute("UPDATE operations SET state='FAILED',attempts=?,outcome=? WHERE operation_id=?", (attempts, result, operation_id))
                return "FAILED"
            state = {"SIMULATED_COMPLETE": "COMPLETED", "UNKNOWN_EXTERNAL_OUTCOME": "RECONCILE", "RETRYABLE_FAILURE": "RETRY"}[result]
            db.execute("UPDATE operations SET state=?,attempts=?,outcome=? WHERE operation_id=?", (state, attempts, result, operation_id))
            return state


class SimulatedExecutor:
    """No process, socket, shell, container, cluster, or fault API is exposed."""

    def execute(self, *, action: str, approved_actions: set[str]) -> str:
        if action not in approved_actions:
            raise PermissionError("simulated action is outside the allowlist")
        return "SIMULATED_COMPLETE"


@dataclass(frozen=True)
class InvestigatorCase:
    case_id: str
    evidence: dict[str, int]
    artifacts: tuple[str, ...]


@dataclass(frozen=True)
class EvaluatorLabel:
    case_id: str
    expected: str


class ResearchFixture:
    def __init__(self, investigator_cases: dict[str, InvestigatorCase], labels: dict[str, EvaluatorLabel], frozen_config: dict[str, str]):
        self._cases = investigator_cases
        self._labels = labels
        self._config = json.dumps(frozen_config, sort_keys=True, separators=(",", ":"))
        self.config_digest = hashlib.sha256(self._config.encode()).hexdigest()

    def investigator_case(self, case_id: str, *, role: str) -> InvestigatorCase:
        if role != "investigator":
            raise PermissionError("investigator view requires investigator role")
        if case_id not in self._cases:
            raise KeyError("case not found")
        return self._cases[case_id]

    def score(self, case_id: str, answer: str, *, role: str) -> bool:
        if role != "evaluator":
            raise PermissionError("scoring requires evaluator role")
        label = self._labels[case_id]
        return answer == label.expected
