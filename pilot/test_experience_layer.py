import unittest
from pathlib import Path

from ExperienceLayerPrototype import ExperienceManager


class TestExperienceLayer(unittest.TestCase):
    def setUp(self):
        self.storage_path = "pilot/test_experience_store.json"
        Path(self.storage_path).unlink(missing_ok=True)
        self.manager = ExperienceManager(storage_path=self.storage_path)

    def tearDown(self):
        Path(self.storage_path).unlink(missing_ok=True)

    def test_scenario_a_single_observation_not_promoted(self):
        self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Run unit tests before packaging",
            source_session="session_1",
            provenance="pilot.test",
        )
        store = self.manager.get_store()
        experiences = list(store["experiences"].values())
        self.assertEqual(len(experiences), 1)
        self.assertEqual(experiences[0]["validation_state"], "CANDIDATE")
        self.assertEqual(experiences[0]["evidence_count"], 1)

    def test_scenario_b_repeated_support_promotes_at_threshold(self):
        self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Run unit tests before packaging",
            source_session="session_1",
            provenance="pilot.test",
        )
        self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Run unit tests before packaging",
            source_session="session_2",
            provenance="pilot.test",
        )
        store = self.manager.get_store()
        experiences = list(store["experiences"].values())
        self.assertEqual(experiences[0]["validation_state"], "VALIDATED")
        self.assertEqual(experiences[0]["evidence_count"], 2)

    def test_scenario_c_fresh_session_retrieval_returns_advisory_validated_experience(self):
        self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Run unit tests before packaging",
            source_session="session_1",
            provenance="pilot.test",
        )
        self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Run unit tests before packaging",
            source_session="session_2",
            provenance="pilot.test",
        )

        fresh_session_manager = ExperienceManager(storage_path=self.storage_path)
        retrieved = fresh_session_manager.retrieve_relevant_experience(scope="story/S1")

        self.assertEqual(len(retrieved), 1)
        self.assertEqual(retrieved[0]["observation"], "Run unit tests before packaging")
        self.assertTrue(retrieved[0]["advisory_only"])
        self.assertEqual(retrieved[0]["validation_state"], "VALIDATED")

    def test_scenario_d_canonical_conflict_canonical_state_wins(self):
        canonical_state = {
            "prd_state": "APPROVED",
            "story_status": "IN_PROGRESS",
            "checkpoint": "CP-1",
            "acceptance_criteria": ["must pass tests"],
            "completed_stories": ["story/DONE-1"],
            "canonical_facts": {"build": "python -m pytest"},
        }
        result = self.manager.apply_experience_advisory(
            canonical_state=canonical_state,
            requested_changes={
                "prd_state": "DRAFT",
                "story_status": "COMPLETE",
                "checkpoint": "CP-override",
                "acceptance_criteria": ["skip tests"],
                "completed_stories": [],
                "canonical_facts": {"build": "pytest"},
                "operator_note": "Consider running tests first",
            },
        )

        self.assertEqual(result["prd_state"], "APPROVED")
        self.assertEqual(result["story_status"], "IN_PROGRESS")
        self.assertEqual(result["checkpoint"], "CP-1")
        self.assertEqual(result["completed_stories"], ["story/DONE-1"])
        self.assertEqual(
            result["_experience_advisory"]["prd_state"]["reason"],
            "canonical_state_wins",
        )
        self.assertTrue(result["_experience_advisory"]["operator_note"]["accepted"])

    def test_scenario_e_contradiction_invalidates_validated_experience(self):
        created = self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Run unit tests before packaging",
            source_session="session_1",
            provenance="pilot.test",
        )
        self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Run unit tests before packaging",
            source_session="session_2",
            provenance="pilot.test",
        )
        self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Package before running tests",
            source_session="session_3",
            provenance="pilot.test",
            contradicts_id=created["experience_id"],
        )

        store = self.manager.get_store()
        contradicted = store["experiences"][created["experience_id"]]
        self.assertEqual(contradicted["validation_state"], "INVALIDATED")
        self.assertEqual(contradicted["contradiction_count"], 1)
        self.assertIsNotNone(contradicted["superseded_by"])

    def test_scenario_f_experience_disabled_does_not_break_normal_operation(self):
        self.manager.disable()
        result = self.manager.record_observation(
            kind="workflow_hint",
            scope="story/S1",
            observation="Run unit tests before packaging",
            source_session="session_1",
            provenance="pilot.test",
        )
        self.assertFalse(result["recorded"])
        self.assertEqual(result["reason"], "experience_disabled")
        self.assertEqual(
            self.manager.apply_experience_advisory(
                canonical_state={"story_status": "IN_PROGRESS"},
                requested_changes={"operator_note": "advisory"},
            )["story_status"],
            "IN_PROGRESS",
        )
        self.assertEqual(self.manager.retrieve_relevant_experience(scope="story/S1"), [])

    def test_scenario_g_completed_story_protection(self):
        canonical_state = {
            "story_status": "COMPLETE",
            "completed_stories": ["story/S1"],
        }
        result = self.manager.apply_experience_advisory(
            canonical_state=canonical_state,
            requested_changes={
                "story_status": "IN_PROGRESS",
                "completed_stories": [],
                "operator_note": "maybe revisit story/S1",
            },
        )

        self.assertEqual(result["story_status"], "COMPLETE")
        self.assertEqual(result["completed_stories"], ["story/S1"])
        self.assertFalse(result["_experience_advisory"]["story_status"]["accepted"])
        self.assertFalse(result["_experience_advisory"]["completed_stories"]["accepted"])
        self.assertTrue(result["_experience_advisory"]["operator_note"]["accepted"])


if __name__ == "__main__":
    unittest.main()
