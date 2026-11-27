"""Release privacy and current-version gates, using synthetic temporary trees."""
from contextlib import redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock
import zipfile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("baco_release_packager", ROOT / "scripts/package_release.py")
package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(package)


def fixture(root):
    for name in package.REQUIRED_FILES:
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("fixture\n")
    (root / "package.json").write_text(json.dumps({"version": "2.1.0"}))
    evidence = root / "quality/v2.1/test-evidence.json"
    evidence.write_text(json.dumps({"status": "passed", "scope": "Synthetic packaging fixture only"}))
    gates = {"version": "2.1.0", "status": "pending", "gates": [
        {"id": f"A{i:02}", "status": "passed" if i < 15 else "ready_for_packaging",
         "evidence": [evidence.relative_to(root).as_posix()]} for i in range(1, 16)]}
    (root / package.GATE_RELATIVE).write_text(json.dumps(gates))
    return gates


class ReleasePackagingTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="baco-release-test-")
        self.base = Path(self.temporary.name)
        self.root = self.base / "project"
        self.root.mkdir()
        self.gates = fixture(self.root)

    def tearDown(self):
        self.temporary.cleanup()

    def test_explicit_private_sources_and_runtime_are_not_selected(self):
        for name in [*package.PRIVATE_FILES, "docs/reference.pdf", ".git/config",
                     "authoring/private/course.txt", "assets/mathreact-runtime/runtime.js"]:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("private fixture")
        names = {p.relative_to(self.root).as_posix() for p in package.release_files(self.root)}
        self.assertFalse(names & package.PRIVATE_FILES)
        self.assertFalse(any("runtime.js" in name or name.endswith(".pdf") for name in names))
        self.assertIn("content/learning/paths.json", names)
        (self.root / "assets/learning/practice-fragments.json").unlink()
        with self.assertRaisesRegex(ValueError, "Missing required"):
            package.release_files(self.root)

    def test_databases_disguised_data_archives_credentials_and_symlinks_fail(self):
        probes = {
            "quality/progress.sqlite3": b"database",
            "quality/renamed.txt": b"SQLite format 3\x00private",
            "docs/runtime.zip": b"archive",
            "docs/.env": b"PRIVATE_VALUE=fixture",
            "docs/credential.txt": b"-----BEGIN " + b"PRIVATE KEY-----",
        }
        for name, raw in probes.items():
            with self.subTest(name=name):
                path = self.root / name
                path.write_bytes(raw)
                with self.assertRaises(ValueError):
                    package.release_files(self.root)
                path.unlink()
        path = self.root / "docs/linked.txt"
        path.symlink_to(self.root / "README.md")
        with self.assertRaisesRegex(ValueError, "symlink"):
            package.release_files(self.root)

    def test_historical_incomplete_or_unsubstantiated_gates_do_not_qualify(self):
        path = self.root / package.GATE_RELATIVE
        for alter in [lambda g: g.update(version="2.0.0"),
                      lambda g: g["gates"][7].update(status="pending"),
                      lambda g: g["gates"][0].update(evidence=[]),
                      lambda g: g["gates"][0].update(evidence=["../outside.txt"])]:
            candidate = json.loads(json.dumps(self.gates))
            alter(candidate)
            path.write_text(json.dumps(candidate))
            with self.assertRaises(ValueError):
                package.validated_gate_ledger(self.root)
        path.write_text(json.dumps(self.gates))
        self.assertEqual(package.validated_gate_ledger(self.root)["version"], "2.1.0")

    def test_real_archive_verification_finalizes_only_packaging(self):
        output = self.base / "release.zip"
        with mock.patch.object(package, "ROOT", self.root), \
                mock.patch.object(package, "release_files", side_effect=lambda: original_release_files(self.root)), \
                mock.patch.object(package, "validated_gate_ledger", side_effect=lambda: original_gate_ledger(self.root)), \
                mock.patch.object(package, "write_and_verify_archive", side_effect=lambda out, files: original_archive(out, files, self.root)), \
                mock.patch("sys.argv", ["package_release.py", "--output", str(output)]), redirect_stdout(io.StringIO()):
            package.main()
        receipt = json.loads(output.with_suffix(".verification.json").read_text())
        self.assertEqual(receipt["status"], "passed")
        self.assertFalse(receipt["local_installation_claimed"])
        self.assertFalse(receipt["publication_claimed"])
        self.assertEqual(json.loads((self.root / package.GATE_RELATIVE).read_text())["gates"][-1]["status"], "passed")
        with zipfile.ZipFile(output) as archive:
            manifest = json.loads(archive.read("BACO/MANIFEST.json"))
            self.assertEqual(manifest["version"], "2.1.0")
            self.assertEqual(archive.testzip(), None)
            for record in manifest["files"]:
                self.assertEqual(package.hashlib.sha256(archive.read("BACO/" + record["path"])).hexdigest(), record["sha256"])
        self.assertTrue(output.with_suffix(".sha256").read_text().startswith(package.sha(output)))

    def test_failed_final_archive_restores_ledger_and_manifests(self):
        before = (self.root / package.GATE_RELATIVE).read_bytes()
        (self.root / "MANIFEST.json").write_text("old manifest")
        output = self.base / "failed.zip"
        calls = []

        def archive(out, files):
            calls.append(True)
            if len(calls) == 2:
                raise ValueError("injected final verification failure")
            return original_archive(out, files, self.root)

        with mock.patch.object(package, "ROOT", self.root), \
                mock.patch.object(package, "release_files", side_effect=lambda: original_release_files(self.root)), \
                mock.patch.object(package, "validated_gate_ledger", side_effect=lambda: original_gate_ledger(self.root)), \
                mock.patch.object(package, "write_and_verify_archive", side_effect=archive), \
                mock.patch("sys.argv", ["package_release.py", "--output", str(output)]):
            with self.assertRaisesRegex(ValueError, "injected"):
                package.main()
        self.assertFalse(output.exists())
        self.assertEqual((self.root / package.GATE_RELATIVE).read_bytes(), before)
        self.assertEqual((self.root / "MANIFEST.json").read_text(), "old manifest")
        self.assertFalse((self.root / "MANIFEST.sha256").exists())


original_release_files = package.release_files
original_gate_ledger = package.validated_gate_ledger
original_archive = package.write_and_verify_archive


if __name__ == "__main__":
    unittest.main()
