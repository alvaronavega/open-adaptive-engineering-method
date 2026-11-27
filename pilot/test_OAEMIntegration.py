import unittest
from toolkit.adoption import OAEMBootstrap as OAEMIntegration
from pathlib import Path
import os
import yaml

class TestOAEMIntegration(unittest.TestCase):
    def setUp(self):
        self.test_dir = Path(os.getcwd()) / "test_project"
        self.test_dir.mkdir(exist_ok=True)
        self.manifest_path = self.test_dir / ".oaem.yaml"
        with open(self.manifest_path, "w") as f:
            yaml.dump({"oaem": "0.1", "mode": "toolkit"}, f)

    def tearDown(self):
        for item in self.test_dir.glob("*"):
            item.unlink()
        self.test_dir.rmdir()

    def test_valid_manifest(self):
        integration = OAEMIntegration(str(self.test_dir))
        manifest = integration.load_manifest()
        self.assertTrue(integration.validate_manifest(manifest))
        self.assertEqual(integration.bootstrap()["status"], "Pronto")

    def test_manifest_missing(self):
        self.manifest_path.unlink()
        integration = OAEMIntegration(str(self.test_dir))
        with self.assertRaises(FileNotFoundError):
            integration.load_manifest()

    def test_invalid_manifest(self):
        invalid_manifest_path = self.test_dir / ".oaem_invalid.yaml"
        with open(invalid_manifest_path, "w") as f:
            yaml.dump({"oaem": "0.1"}, f)  # Missing "mode"
        
        integration = OAEMIntegration(str(self.test_dir))
        with self.assertRaises(ValueError):
            integration.validate_manifest({"oaem": "0.1"})

    def test_project_preservation(self):
        readme_path = self.test_dir / "README.md"
        readme_path.touch()

        integration = OAEMIntegration(str(self.test_dir))
        self.assertTrue(readme_path.exists(), "README should still exist after integration operations.")

    def test_git_dirty(self):
        git_dirty_file = self.test_dir / "untracked.txt"
        git_dirty_file.touch()

        integration = OAEMIntegration(str(self.test_dir))
        self.assertTrue(git_dirty_file.exists(), "Untracked files should still exist after integration operations.")

    def test_agent_instructions(self):
        agents_md_path = self.test_dir / "AGENTS.md"
        agents_md_path.touch()

        integration = OAEMIntegration(str(self.test_dir))
        self.assertTrue(agents_md_path.exists(), "AGENTS.md should not be overwritten by integration.")

if __name__ == "__main__":
    unittest.main()
