"""Synthetic M0.4 feasibility helpers; no production adapters or live actions."""

from __future__ import annotations

from dataclasses import dataclass
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import re
import sqlite3
from typing import Iterator, Literal
from datetime import datetime, timezone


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

    _identifier = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,99}$")

    def put(self, payload: bytes, ref: EvidenceRef, *, frozen: bool = False) -> EvidenceRef:
        for value in (ref.evidence_id, ref.application_id, ref.environment_id, ref.architecture_version):
            if not self._identifier.fullmatch(value):
                raise ValueError("invalid evidence identifier")
        digest = hashlib.sha256(payload).hexdigest()
        if ref.digest and ref.digest != digest:
            raise ValueError("evidence digest does not match content")
        if Path(ref.artifact_name).name != ref.artifact_name:
            raise ValueError("artifact name must be a single path component")
        area = "frozen-research" if frozen else "operational"
        target = self.root / area / digest / ref.evidence_id
        target.mkdir(parents=True, exist_ok=True)
        stored = EvidenceRef(**{**ref.__dict__, "digest": digest})
        metadata = target / "metadata.json"
        payload_path = target / "payload"
        if frozen and (metadata.exists() or payload_path.exists()):
            if not metadata.is_file() or not payload_path.is_file():
                raise FileExistsError("frozen evidence record is incomplete and immutable")
            existing = EvidenceRef(**json.loads(metadata.read_text(encoding="utf-8")))
            if existing != stored or hashlib.sha256(payload_path.read_bytes()).hexdigest() != digest:
                raise FileExistsError("frozen evidence identity already exists with different content or metadata")
            return existing
        payload_path.write_bytes(payload)
        temporary = target / "metadata.json.tmp"
        temporary.write_text(json.dumps(stored.__dict__, sort_keys=True), encoding="utf-8")
        temporary.replace(metadata)
        return stored

    def _read_area(self, area: str, ref: EvidenceRef, *, application_id: str, environment_id: str) -> bytes:
        if not self._identifier.fullmatch(ref.evidence_id) or not re.fullmatch(r"[a-f0-9]{64}", ref.digest):
            raise ValueError("invalid evidence reference")
        if ref.application_id != application_id or ref.environment_id != environment_id:
            raise PermissionError("evidence scope mismatch")
        target = self.root / area / ref.digest / ref.evidence_id
        metadata = target / "metadata.json"
        payload_path = target / "payload"
        if not payload_path.is_file() or not metadata.is_file():
            raise FileNotFoundError("evidence artifact missing")
        stored = EvidenceRef(**json.loads(metadata.read_text(encoding="utf-8")))
        if stored != ref:
            raise PermissionError("evidence reference metadata mismatch")
        payload = payload_path.read_bytes()
        if hashlib.sha256(payload).hexdigest() != stored.digest:
            raise ValueError("evidence checksum mismatch")
        return payload


class OperationalArtifactReader:
    def __init__(self, store: ScopedArtifactStore):
        self._store = store

    def read(self, ref: EvidenceRef, *, application_id: str, environment_id: str) -> bytes:
        return self._store._read_area("operational", ref, application_id=application_id, environment_id=environment_id)


class FrozenResearchArtifactReader:
    def __init__(self, store: ScopedArtifactStore):
        self._store = store

    def read(self, ref: EvidenceRef, *, application_id: str, environment_id: str, role: str) -> bytes:
        if role != "evaluator":
            raise PermissionError("frozen research evidence is evaluator-protected")
        return self._store._read_area("frozen-research", ref, application_id=application_id, environment_id=environment_id)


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
            db.execute("BEGIN IMMEDIATE")
            cursor = db.execute("UPDATE operations SET state='LEASED', fence=fence+1 WHERE operation_id=? AND state IN ('PENDING','RETRY')", (operation_id,))
            if cursor.rowcount != 1:
                raise RuntimeError("operation is not leaseable")
            row = db.execute("SELECT fence FROM operations WHERE operation_id=?", (operation_id,)).fetchone()
            return int(row[0])

    def record_result(self, operation_id: str, fence: int, result: str) -> str:
        if result not in {"SIMULATED_COMPLETE", "UNKNOWN_EXTERNAL_OUTCOME", "RETRYABLE_FAILURE"}:
            raise ValueError("unsupported simulated result")
        with self._transaction() as db:
            db.execute("BEGIN IMMEDIATE")
            current = db.execute("SELECT fence,state,attempts FROM operations WHERE operation_id=?", (operation_id,)).fetchone()
            if current is None or current[0] != fence or current[1] != "LEASED":
                raise PermissionError("stale worker fence")
            attempts = current[2] + (1 if result == "RETRYABLE_FAILURE" else 0)
            if attempts > 3:
                cursor = db.execute("UPDATE operations SET state='FAILED',attempts=?,outcome=? WHERE operation_id=? AND fence=? AND state='LEASED'", (attempts, result, operation_id, fence))
                if cursor.rowcount != 1:
                    raise PermissionError("stale worker fence")
                return "FAILED"
            state = {"SIMULATED_COMPLETE": "COMPLETED", "UNKNOWN_EXTERNAL_OUTCOME": "RECONCILE", "RETRYABLE_FAILURE": "RETRY"}[result]
            cursor = db.execute("UPDATE operations SET state=?,attempts=?,outcome=? WHERE operation_id=? AND fence=? AND state='LEASED'", (state, attempts, result, operation_id, fence))
            if cursor.rowcount != 1:
                raise PermissionError("stale worker fence")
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


@dataclass(frozen=True)
class ScopedPrincipal:
    subject: str
    role: Literal["operator", "investigator", "evaluator"]
    application_id: str
    environment_id: str


def authorize_fixture(principal: ScopedPrincipal, *, application_id: str, environment_id: str, action: str) -> None:
    """Synthetic policy decision only; this does not verify tokens or identities."""
    if principal.application_id != application_id or principal.environment_id != environment_id:
        raise PermissionError("principal scope mismatch")
    allowed = {
        "operator": {"read", "investigate"},
        "investigator": {"read", "investigate"},
        "evaluator": {"score"},
    }
    if action not in allowed[principal.role]:
        raise PermissionError("role does not allow action")


@dataclass(frozen=True)
class ScopedSignal:
    signal_id: str
    application_id: str
    environment_id: str
    timestamp: str
    kind: Literal["metric", "log", "trace"]
    payload: str


@dataclass(frozen=True)
class SignalQuery:
    application_id: str
    environment_id: str
    start: str
    end: str
    kinds: tuple[Literal["metric", "log", "trace"], ...]


class ScopedSignalAdapter:
    def __init__(self, signals: tuple[ScopedSignal, ...]):
        self._signals = signals

    def query(self, request: SignalQuery) -> dict[str, object]:
        def instant(value: str) -> datetime:
            parsed = datetime.fromisoformat(value)
            if parsed.utcoffset() is None:
                raise ValueError("signal timestamps must include a timezone offset")
            return parsed.astimezone(timezone.utc)

        start = instant(request.start)
        end = instant(request.end)
        if start > end:
            raise ValueError("query interval is reversed")
        selected = [
            item for item in self._signals
            if item.application_id == request.application_id
            and item.environment_id == request.environment_id
            and item.kind in request.kinds
            and start <= instant(item.timestamp) <= end
        ]
        selected.sort(key=lambda item: (instant(item.timestamp), item.signal_id))
        present = {item.kind for item in selected}
        return {
            "signals": tuple(selected),
            "missing": tuple(kind for kind in request.kinds if kind not in present),
        }


@dataclass(frozen=True)
class RegEvidence:
    evidence_id: str
    digest: str
    provenance: str


@dataclass(frozen=True)
class RegExperience:
    experience_id: str
    application_id: str
    environment_id: str
    architecture_version: str
    summary: str
    evidence: tuple[RegEvidence, ...]


class LocalRegProof:
    """SQLite typed REG sketch; not a PostgreSQL/pgvector qualification."""

    def __init__(self, db_path: Path):
        self.db_path = db_path
        with sqlite3.connect(db_path) as db:
            db.execute("PRAGMA foreign_keys=ON")
            db.executescript("""
                CREATE TABLE IF NOT EXISTS experiences (
                    experience_id TEXT PRIMARY KEY,
                    application_id TEXT NOT NULL,
                    environment_id TEXT NOT NULL,
                    architecture_version TEXT NOT NULL,
                    summary TEXT NOT NULL CHECK(length(trim(summary)) > 0)
                );
                CREATE TABLE IF NOT EXISTS evidence (
                    experience_id TEXT NOT NULL REFERENCES experiences(experience_id) ON DELETE CASCADE,
                    evidence_id TEXT NOT NULL,
                    digest TEXT NOT NULL CHECK(length(digest) = 64),
                    provenance TEXT NOT NULL CHECK(length(trim(provenance)) > 0),
                    PRIMARY KEY(experience_id, evidence_id)
                );
            """)

    def put(self, experience: RegExperience) -> None:
        if not all((experience.experience_id, experience.application_id, experience.environment_id,
                    experience.architecture_version, experience.summary.strip())):
            raise ValueError("REG experience fields must be nonblank")
        with sqlite3.connect(self.db_path) as db:
            db.execute("PRAGMA foreign_keys=ON")
            db.execute(
                "INSERT INTO experiences VALUES (?, ?, ?, ?, ?)",
                (experience.experience_id, experience.application_id, experience.environment_id,
                 experience.architecture_version, experience.summary),
            )
            for evidence in experience.evidence:
                if len(evidence.digest) != 64 or any(ch not in "0123456789abcdef" for ch in evidence.digest):
                    raise ValueError("evidence digest must be lowercase SHA-256")
                db.execute("INSERT INTO evidence VALUES (?, ?, ?, ?)",
                           (experience.experience_id, evidence.evidence_id, evidence.digest, evidence.provenance))

    def find(self, *, application_id: str, environment_id: str) -> tuple[RegExperience, ...]:
        with sqlite3.connect(self.db_path) as db:
            parents = db.execute(
                "SELECT experience_id, application_id, environment_id, architecture_version, summary "
                "FROM experiences WHERE application_id=? AND environment_id=? ORDER BY experience_id",
                (application_id, environment_id),
            ).fetchall()
            results = []
            for row in parents:
                evidence_rows = db.execute(
                    "SELECT evidence_id,digest,provenance FROM evidence WHERE experience_id=? ORDER BY evidence_id",
                    (row[0],),
                ).fetchall()
                results.append(RegExperience(*row, evidence=tuple(RegEvidence(*item) for item in evidence_rows)))
            return tuple(results)
