import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.preflight import JOINTS, cache_root, inspect_profile


class InventoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "fixture.json"
        self.data = {name: dict(id=i, range_min=1000, range_max=2000, drive_mode=0,
                                homing_offset=-20) for i, name in enumerate(JOINTS, 1)}

    def inspect(self):
        self.file.write_text(json.dumps(self.data))
        before = self.file.read_bytes()
        result = inspect_profile(self.file)
        self.assertEqual(before, self.file.read_bytes())
        return result

    def test_structure_does_not_certify_identity(self):
        self.assertIn("unverified", self.inspect())

    def test_wrong_id(self):
        self.data["gripper"]["id"] = 5
        self.assertIn("unexpected motor ID", self.inspect())

    def test_bad_spans(self):
        for high in (900, 1000):
            self.data["gripper"]["range_max"] = high
            self.assertIn("range", self.inspect())

    def test_missing_fields(self):
        del self.data["wrist_roll"]["homing_offset"]
        self.assertIn("missing", self.inspect())
        del self.data["wrist_roll"]
        self.assertIn("missing", self.inspect())

    def test_unreadable(self):
        self.file.write_text("{")
        self.assertIn("Cannot read", inspect_profile(self.file))

    def test_explicit_overrides(self):
        with patch.dict("os.environ", {"HF_LEROBOT_HOME": "/example",
                                      "HF_LEROBOT_CALIBRATION": "/other"}, clear=True):
            self.assertEqual(cache_root(), Path("/other"))


if __name__ == "__main__":
    unittest.main()
