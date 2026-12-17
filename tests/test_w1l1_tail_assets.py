import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


class W1L1TailAssets(unittest.TestCase):
    def test_video_derived_backgrounds_rebuild_exactly(self):
        subprocess.run([sys.executable, "tools/convert_w1l1_tail.py", "--check"], cwd=ROOT, check=True)

    def test_source_frames_and_estimates_are_recorded(self):
        manifest = json.loads((ROOT / "assets/w1l1_tail_manifest.json").read_text())
        self.assertEqual([view["source_seconds"] for view in manifest["views"]], [214, 224, 294, 314, 339, 364])
        self.assertTrue(all(view["geometry"] == "provisional" for view in manifest["views"]))
        self.assertTrue(all(view["observed_pixels_preserved"] > 25000 for view in manifest["views"]))


if __name__ == "__main__":
    unittest.main()
