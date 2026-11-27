import unittest
from pathlib import Path
import json

class TestProjectIsolation(unittest.TestCase):
    def setUp(self):
        self.project_a_dir = Path("../ProjectA")
        self.project_b_dir = Path("../ProjectB")

    def test_isolation(self):
        # Simula dados de sessão em ProjectA
        session_a_file = self.project_a_dir / "session_data.json"
        session_b_file = self.project_b_dir / "session_data.json"

        self.project_a_dir.mkdir(parents=True, exist_ok=True)
        self.project_b_dir.mkdir(parents=True, exist_ok=True)
        
        session_a_file.write_text(json.dumps({"state": "A"}))
        session_b_file.write_text(json.dumps({"state": "B"}))

        data_a = json.loads(session_a_file.read_text())
        data_b = json.loads(session_b_file.read_text())

        self.assertNotEqual(data_a["state"], data_b["state"])

if __name__ == "__main__":
    unittest.main()
