"""Offline, fresh-venv installation and a genuine launched HTTP process."""
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import time
import unittest
from urllib.error import URLError
from urllib.request import urlopen

from test_backend import ROOT, fixture_content


class LauncherTest(unittest.TestCase):
    def test_clean_offline_venv_launch_backup_export_and_conflict(self):
        with tempfile.TemporaryDirectory(prefix="baco-clean-install-") as temporary:
            base = Path(temporary)
            project = base / "BACO"
            project.mkdir()
            fixture_content(project, cards=2)
            shutil.copytree(ROOT / "server", project / "server", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(ROOT / "wheelhouse", project / "wheelhouse")
            for name in ("setup-baco.sh", "start-baco.sh", "requirements.lock"):
                shutil.copy2(ROOT / name, project / name)
            installed = subprocess.run(["./setup-baco.sh"], cwd=project, capture_output=True, text=True, timeout=60)
            self.assertEqual(installed.returncode, 0, installed.stdout + installed.stderr)
            self.assertNotIn("https://", installed.stdout)
            sock = socket.socket(); sock.bind(("127.0.0.1", 0)); port = sock.getsockname()[1]; sock.close()
            env = {**os.environ, "BACO_DATA_DIR": str(base / "data"), "BACO_PORT": str(port)}
            process = subprocess.Popen(["./start-baco.sh", "--no-browser"], cwd=project, env=env,
                                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            try:
                deadline = time.monotonic() + 15
                while True:
                    if process.poll() is not None:
                        self.fail("Launcher terminated: " + str(process.communicate()))
                    try:
                        with urlopen(f"http://127.0.0.1:{port}/api/v1/bootstrap", timeout=1) as response:
                            health = json.load(response)
                        break
                    except URLError:
                        if time.monotonic() >= deadline:
                            raise
                        time.sleep(.05)
                self.assertTrue(health["ok"])
                self.assertEqual(health["app_version"], "2.1.0")
                conflict = subprocess.run(["./start-baco.sh", "--no-browser"], cwd=project, env=env,
                                          capture_output=True, text=True, timeout=10)
                self.assertNotEqual(conflict.returncode, 0)
                self.assertIn("in use", conflict.stderr)
                for command in (["verify"], ["backup"], ["export", "--output", str(base / "history.json")]):
                    result = subprocess.run([".venv/bin/python", "-m", "server.cli", *command], cwd=project,
                                            env=env, capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(json.loads((base / "history.json").read_text())["schema_version"], 2)
                self.assertTrue(list((base / "data/backups").glob("*.sqlite3")))
                self.assertFalse(list(project.rglob("study.sqlite3")))
            finally:
                process.terminate()
                process.communicate(timeout=10)


if __name__ == "__main__":
    unittest.main()
