"""The export must work without any catalog assets, compilation or server."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PlayerExport(unittest.TestCase):
    def test_extract_and_protect_existing_files(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder, "Đồ họa")
            command = [sys.executable, "-B", ROOT / "tools/export_player.py", target]
            subprocess.run(
                command, check=True, capture_output=True, env=dict(os.environ, PYTHONIOENCODING="cp1252")
            )
            script = target / "hoa-pho-player.js"
            standalone = target / "hoa-pho-player.html"
            self.assertCountEqual(target.iterdir(), [script, standalone])
            js = script.read_text(encoding="utf-8")
            html = standalone.read_text(encoding="utf-8")
            self.assertIn((ROOT / "LICENSE").read_text(encoding="utf-8").strip(), js)
            self.assertIn("customElements.define('hoa-pho-player'", js)
            self.assertEqual(html.count(js), 1)
            self.assertIn("default-src 'none'", html)
            self.assertNotRegex(
                html,
                r'(?i)(?:<img\b|<svg\b|<script\s+src|base64,|id="library"|phoDong|99scw\.cn|cotienlo\.com)',
            )
            # Simulate a developer's local edit in this temporary directory.
            script.write_text("local change", encoding="utf-8")
            result = subprocess.run(command, check=False, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(script.read_text(encoding="utf-8"), "local change")


if __name__ == "__main__":
    unittest.main()
