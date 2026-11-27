#!/usr/bin/env python3
"""Package the current BACO release after its versioned acceptance gates pass.

The release is a fresh public tree, never a copy of the private Git history.
Actual ZIP checks finalize A15. Installation and publication are separate.
"""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import os
import re
import stat
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = "2.1.0"
GATE_RELATIVE = "quality/v2.1/release-gates.json"
ALLOWED_DIRS = {
    "assets", "content", "authoring", "src", "scripts", "server", "migrations",
    "skills", "references", "tests", "quality", "licenses", "wheelhouse", "docs", ".github",
}
ALLOWED_FILES = {
    "index.html", "cours.html", "td1.html", "td2.html", "td3.html", "td4.html", "td5.html",
    "flashcards.html", "revision.html", "README.md", "VALIDATION.md", "requirements.lock",
    "setup-baco.sh", "start-baco.sh", "package.json", "package-lock.json", "backend-contract.md", ".gitignore",
}
PRIVATE_FILES = {
    "authoring/official-course.txt",
    "docs/BACO_V2_TECHNICAL_PLAN_R2.md",
    "docs/BACO_V2_PRO_IMPLEMENTATION_PROMPT_R2.md",
}
EXCLUDED_PARTS = {
    "__pycache__", ".venv", "node_modules", ".git", "build", "backups", "exports",
    "mathreact-runtime", "mathreact-studio-kit", "private", "personal-data",
}
REQUIRED_FILES = (ALLOWED_FILES - {"package-lock.json", ".gitignore"}) | {
    GATE_RELATIVE, "server/adaptive.py", "migrations/002_adaptive_study.sql",
    "content/learning/paths.json", "content/learning/hints.json",
    "assets/learning/practice-fragments.json", "assets/learning/hints-fragments.json",
    "assets/learning/fragments.json", "src/adaptive.js", "docs/ADAPTIVE_API.md",
    "docs/INSTALL_AND_UPDATE.md", "docs/THIRD_PARTY_AND_SOURCES.md",
}
DATABASE_SUFFIXES = {".sqlite", ".sqlite3", ".db"}
ARCHIVE_SUFFIXES = {".zip", ".7z", ".rar", ".tar", ".gz", ".tgz", ".xz"}
SECRET_NAMES = {"credentials.json", "token.json", "tokens.json", "id_rsa", "id_ed25519"}
SECRET_PATTERN = re.compile(
    rb"-----BEGIN (?:[A-Z ]+)?PRIVATE KEY-----|(?:gh[pousr]_[A-Za-z0-9]{30,})|(?:github_pat_[A-Za-z0-9_]{50,})"
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def excluded(relative):
    return (relative.as_posix() in PRIVATE_FILES
            or any(part in EXCLUDED_PARTS for part in relative.parts)
            or relative.suffix.lower() == ".pdf")


def release_files(root=ROOT):
    """Select public application sources; reject data and unsafe artifacts."""
    selected = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if excluded(relative):
            continue
        if relative.parts[0] not in ALLOWED_DIRS and relative.as_posix() not in ALLOWED_FILES:
            continue
        if path.is_symlink():
            raise ValueError("Release symlink: " + str(relative))
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if (suffix in DATABASE_SUFFIXES | {".pyc", ".pyo"}
                or path.name.endswith(("-wal", "-shm"))
                or path.name.startswith(("study-export", "baco-export", "personal-progress"))):
            raise ValueError("Personal data or cache file in release: " + str(relative))
        if suffix in ARCHIVE_SUFFIXES:
            raise ValueError("Unreviewed nested archive in release: " + str(relative))
        if suffix == ".whl" and relative.parts[0] != "wheelhouse":
            raise ValueError("Wheel outside the locked dependency directory: " + str(relative))
        if (path.name in SECRET_NAMES or path.name == ".env" or path.name.startswith(".env.")
                or suffix in {".pem", ".key", ".p12", ".pfx"}):
            raise ValueError("Credential-like file in release: " + str(relative))
        raw = path.read_bytes()
        if raw[:16] == b"SQLite format 3\x00":
            raise ValueError("SQLite content under a non-database name: " + str(relative))
        # These patterns catch common accidents, not every possible secret.
        if SECRET_PATTERN.search(raw):
            raise ValueError("Credential-like content in release: " + str(relative))
        selected.append(path)
    missing = REQUIRED_FILES - {p.relative_to(root).as_posix() for p in selected}
    if missing:
        raise ValueError("Missing required release files: " + ", ".join(sorted(missing)))
    return selected


def validated_gate_ledger(root=ROOT):
    if json.loads((root / "package.json").read_text())["version"] != VERSION:
        raise ValueError("Package version does not match this release packager.")
    gates = json.loads((root / GATE_RELATIVE).read_text())
    if gates.get("version") != VERSION:
        raise ValueError("Current release gates must identify version " + VERSION)
    entries = gates.get("gates", [])
    if [g.get("id") for g in entries] != [f"A{i:02}" for i in range(1, 16)]:
        raise ValueError("Exactly the current release's A01 through A15 are required.")
    if any(g.get("status") != "passed" for g in entries[:14]):
        raise ValueError("All current A01-A14 gates must pass first; historical results do not qualify.")
    if entries[14].get("status") not in {"ready_for_packaging", "passed"}:
        raise ValueError("A15 must be ready_for_packaging after its prerequisite review.")
    for entry in entries[:14]:
        evidence = entry.get("evidence", [])
        if not evidence or not isinstance(evidence, list):
            raise ValueError(entry["id"] + " requires actual evidence files.")
        for name in evidence:
            relative = PurePosixPath(name)
            if (relative.is_absolute() or ".." in relative.parts or "\\" in name
                    or excluded(relative) or not (root / name).is_file()):
                raise ValueError(entry["id"] + " has unsafe, private or missing evidence: " + name)
    return gates


def write_and_verify_archive(output, selected, root=ROOT):
    records = [{"path": p.relative_to(root).as_posix(), "size": p.stat().st_size,
                "sha256": sha(p), "mode": "0755" if p.name.endswith(".sh") else "0644"}
               for p in selected]
    manifest = {
        "version": VERSION, "files": records, "file_count": len(records),
        "personal_data_included": False, "candidate_gates": GATE_RELATIVE,
        "excluded": ["private Git history", "personal databases, backups and exports",
                     "virtual environments and build intermediates", "raw course PDF/text extract",
                     "private implementation requests and transfer identifiers", "private MathReact runtime"],
        "license_notice": "Existing notices and permissions are preserved. No new blanket license is assigned.",
        "installation": "Local activation and public publication require separate postcondition receipts.",
    }
    (root / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    (root / "MANIFEST.sha256").write_text("".join(f'{r["sha256"]}  {r["path"]}\n' for r in records))
    packaged = selected + [root / "MANIFEST.json", root / "MANIFEST.sha256"]
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in packaged:
            name = "BACO/" + path.relative_to(root).as_posix()
            info = zipfile.ZipInfo(name, date_time=(2026, 11, 27, 0, 0, 0))
            mode = 0o755 if path.name.endswith(".sh") else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None:
            raise ValueError("ZIP CRC integrity failure")
        names = archive.namelist()
        expected = {"BACO/" + p.relative_to(root).as_posix() for p in packaged}
        if len(names) != len(set(names)) or set(names) != expected:
            raise ValueError("Duplicate, missing or extra archive member")
        for name in names:
            member = PurePosixPath(name)
            if member.is_absolute() or ".." in member.parts or member.parts[0] != "BACO" or "\\" in name:
                raise ValueError("Unsafe archive path")
        for record in records:
            raw = archive.read("BACO/" + record["path"])
            if len(raw) != record["size"] or hashlib.sha256(raw).hexdigest() != record["sha256"]:
                raise ValueError("Archive member digest mismatch: " + record["path"])
        for name in ["MANIFEST.json", "MANIFEST.sha256"]:
            if archive.read("BACO/" + name) != (root / name).read_bytes():
                raise ValueError("Manifest bytes mismatch")
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--replace", action="store_true", help="Replace an existing output archive after validation")
    parser.add_argument("--scan-only", action="store_true", help="Check public file selection without packaging or gate changes")
    args = parser.parse_args()
    if args.scan_only:
        selected = release_files()
        print(json.dumps({"status": "passed", "version": VERSION, "public_files": len(selected),
                          "explicit_private_exclusions": sorted(PRIVATE_FILES),
                          "installation_claimed": False, "publication_claimed": False}, indent=2))
        return
    if args.output is None:
        parser.error("--output is required unless --scan-only is used")
    output = args.output.resolve()
    if output.is_relative_to(ROOT):
        raise SystemExit("Place the release archive outside the project.")
    if output.exists() and not args.replace:
        raise SystemExit("Output exists; use a new path or explicit --replace.")
    gates = validated_gate_ledger()
    entries = gates["gates"]
    preserved = {name: (ROOT / name).read_bytes() if (ROOT / name).exists() else None
                 for name in (GATE_RELATIVE, "MANIFEST.json", "MANIFEST.sha256")}
    output.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(prefix=".baco-release-", suffix=".zip", dir=output.parent)
    os.close(handle)
    temporary = Path(temporary_name)
    committed = False
    try:
        write_and_verify_archive(temporary, release_files())
        entries[14]["status"] = "passed"
        entries[14]["archive_checks"] = [
            "required current files present", "private source exclusions", "no personal SQLite or cache files",
            "no nested runtime/archive or credential-like files", "safe unique member paths",
            "CRC integrity", "every member length and SHA-256", "manifest byte equality",
        ]
        gates["status"] = "passed"
        gates["archive_verification"] = "A preliminary archive and the final archive were verified. The external .verification.json records the final archive digest."
        (ROOT / GATE_RELATIVE).write_text(json.dumps(gates, ensure_ascii=False, indent=2) + "\n")
        records = write_and_verify_archive(temporary, release_files())
        digest = sha(temporary)
        result = {
            "status": "passed", "version": VERSION, "archive": output.name,
            "bytes": temporary.stat().st_size, "sha256": digest,
            "manifest_sha256": sha(ROOT / "MANIFEST.json"), "manifest_files": len(records),
            "archive_members": len(records) + 2, "private_databases": 0,
            "all_fifteen_current_gates": "passed", "preliminary_archive_verified": True,
            "final_archive_verified_after_gate_finalization": True,
            "local_installation_claimed": False, "publication_claimed": False,
        }
        os.replace(temporary, output)
        committed = True
        output.with_suffix(".sha256").write_text(digest + "  " + output.name + "\n")
        output.with_suffix(".verification.json").write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result, indent=2))
    finally:
        if not committed:
            for name, original in preserved.items():
                target = ROOT / name
                if original is None:
                    target.unlink(missing_ok=True)
                else:
                    target.write_bytes(original)
        temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    main()

