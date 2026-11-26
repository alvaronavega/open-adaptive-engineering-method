"""
Minimal OAEM-native Experience Layer pilot.

Goals:
- Persist operational observations across fresh sessions.
- Promote repeated independent observations into validated advisory experience.
- Never override canonical repository state.
- Support contradiction-driven invalidation.
- Be disable-able without affecting normal execution.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def stable_id(kind: str, scope: str, observation: str) -> str:
    raw = f"{kind}|{scope}|{observation}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:16]


@dataclass
class ObservationRecord:
    experience_id: str
    kind: str
    scope: str
    observation: str
    source_session: str
    provenance: str
    recorded_at: str
    contradicts_id: str | None = None


@dataclass
class ExperienceRecord:
    experience_id: str
    kind: str
    scope: str
    observation: str
    evidence_count: int
    contradiction_count: int
    validation_state: str
    advisory_only: bool
    created_at: str
    updated_at: str
    validated_at: str | None
    invalidated_at: str | None
    superseded_by: str | None
    sources: list[str]
    provenance: list[str]


class ExperienceManager:
    """
    Deterministic pilot rules:
    - A single observation stays as a candidate only.
    - Promotion to VALIDATED requires >= min_supporting_observations independent sessions.
    - Contradiction invalidates a validated experience when contradiction_count >= contradiction_threshold.
    - Retrieval returns advisory experience only.
    - Canonical state always wins over experience.
    """

    def __init__(
        self,
        storage_path: str = "pilot/experience-store.json",
        enabled: bool = True,
        min_supporting_observations: int = 2,
        contradiction_threshold: int = 1,
    ) -> None:
        self.storage_path = Path(storage_path)
        self.enabled = enabled
        self.min_supporting_observations = min_supporting_observations
        self.contradiction_threshold = contradiction_threshold
        self._store = self._load_store()

    def _load_store(self) -> dict[str, Any]:
        if not self.storage_path.exists():
            return {
                "meta": {
                    "version": 1,
                    "experience_enabled": self.enabled,
                    "authority_hierarchy": [
                        "canonical_repository_state",
                        "validated_experience",
                        "ephemeral_observation",
                        "agent_inference",
                    ],
                },
                "observations": [],
                "experiences": {},
            }
        return json.loads(self.storage_path.read_text(encoding="utf-8"))

    def _save_store(self) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        self._store["meta"]["experience_enabled"] = self.enabled
        self.storage_path.write_text(
            json.dumps(self._store, indent=2, sort_keys=True),
            encoding="utf-8",
        )

    def record_observation(
        self,
        *,
        kind: str,
        scope: str,
        observation: str,
        source_session: str,
        provenance: str,
        contradicts_id: str | None = None,
    ) -> dict[str, Any]:
        if not self.enabled:
            return {"recorded": False, "reason": "experience_disabled"}

        experience_id = stable_id(kind, scope, observation)
        record = ObservationRecord(
            experience_id=experience_id,
            kind=kind,
            scope=scope,
            observation=observation,
            source_session=source_session,
            provenance=provenance,
            recorded_at=utc_now(),
            contradicts_id=contradicts_id,
        )
        self._store["observations"].append(asdict(record))
        self._reconcile_experience(record)
        self._save_store()
        return {"recorded": True, "experience_id": experience_id}

    def _reconcile_experience(self, record: ObservationRecord) -> None:
        experience_id = record.experience_id
        experiences = self._store["experiences"]

        if experience_id not in experiences:
            experiences[experience_id] = asdict(
                ExperienceRecord(
                    experience_id=experience_id,
                    kind=record.kind,
                    scope=record.scope,
                    observation=record.observation,
                    evidence_count=0,
                    contradiction_count=0,
                    validation_state="CANDIDATE",
                    advisory_only=True,
                    created_at=record.recorded_at,
                    updated_at=record.recorded_at,
                    validated_at=None,
                    invalidated_at=None,
                    superseded_by=None,
                    sources=[],
                    provenance=[],
                )
            )

        exp = experiences[experience_id]
        exp["updated_at"] = record.recorded_at

        if record.contradicts_id:
            contradicted = experiences.get(record.contradicts_id)
            if contradicted:
                contradicted["contradiction_count"] += 1
                contradicted["updated_at"] = record.recorded_at
                if contradicted["contradiction_count"] >= self.contradiction_threshold:
                    contradicted["validation_state"] = "INVALIDATED"
                    contradicted["invalidated_at"] = record.recorded_at
                    contradicted["superseded_by"] = experience_id

        supporting_sessions = sorted(
            {
                obs["source_session"]
                for obs in self._store["observations"]
                if obs["experience_id"] == experience_id and not obs.get("contradicts_id")
            }
        )
        provenance = sorted(
            {
                obs["provenance"]
                for obs in self._store["observations"]
                if obs["experience_id"] == experience_id and not obs.get("contradicts_id")
            }
        )

        exp["sources"] = supporting_sessions
        exp["provenance"] = provenance
        exp["evidence_count"] = len(supporting_sessions)

        if (
            exp["validation_state"] != "INVALIDATED"
            and exp["evidence_count"] >= self.min_supporting_observations
        ):
            exp["validation_state"] = "VALIDATED"
            exp["validated_at"] = exp["validated_at"] or record.recorded_at
        elif exp["validation_state"] != "INVALIDATED":
            exp["validation_state"] = "CANDIDATE"

    def retrieve_relevant_experience(self, *, scope: str, kind: str | None = None) -> list[dict[str, Any]]:
        if not self.enabled:
            return []

        result = []
        for exp in self._store["experiences"].values():
            if exp["scope"] != scope:
                continue
            if kind is not None and exp["kind"] != kind:
                continue
            if exp["validation_state"] != "VALIDATED":
                continue
            result.append(
                {
                    "experience_id": exp["experience_id"],
                    "kind": exp["kind"],
                    "scope": exp["scope"],
                    "observation": exp["observation"],
                    "advisory_only": True,
                    "validation_state": exp["validation_state"],
                    "evidence_count": exp["evidence_count"],
                    "sources": list(exp["sources"]),
                }
            )
        return result

    def apply_experience_advisory(
        self,
        *,
        canonical_state: dict[str, Any],
        requested_changes: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Simulates how a future Ralph session must preserve authority:
        experience may suggest advisory fields only and must not touch protected canonical keys.
        """
        protected_keys = {
            "prd_state",
            "story_status",
            "checkpoint",
            "acceptance_criteria",
            "completed_stories",
            "canonical_facts",
        }
        result = dict(canonical_state)
        advisory = {}

        for key, value in requested_changes.items():
            if key in protected_keys:
                advisory[key] = {
                    "accepted": False,
                    "reason": "canonical_state_wins",
                    "proposed_value": value,
                }
                continue
            advisory[key] = {"accepted": True, "proposed_value": value}

        result["_experience_advisory"] = advisory
        return result

    def disable(self) -> None:
        self.enabled = False
        self._save_store()

    def enable(self) -> None:
        self.enabled = True
        self._save_store()

    def get_store(self) -> dict[str, Any]:
        return self._store
