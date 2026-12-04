#!/usr/bin/env python3
"""Verify and unpack the two self-contained recovery bundles."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import stat
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
DESTINATION = ROOT / "build-project"


def main():
    manifest = json.loads((ROOT / "bundle-manifest.json").read_text())
    bundles = manifest["bundles"]
    if set(bundles) != {"project.zip", "toolchain.zip"}:
        raise ValueError("The bundle manifest must name project.zip and toolchain.zip")
    if DESTINATION.exists():
        raise ValueError("build-project already exists; use a fresh checkout or remove that generated folder first")
    seen = set()
    # Validate both archives completely before writing either one.
    for name, expected in bundles.items():
        path = ROOT / name
        if not path.is_file():
            raise ValueError("Upload this required file beside bootstrap.py: " + name)
        data = path.read_bytes()
        if len(data) != expected["bytes"] or hashlib.sha256(data).hexdigest() != expected["sha256"]:
            raise ValueError("Incomplete or modified archive: " + name + "; upload the original supplied file")
        with zipfile.ZipFile(path) as archive:
            if archive.testzip() is not None:
                raise ValueError("Corrupt archive: " + name)
            for entry in archive.infolist():
                item = PurePosixPath(entry.filename)
                if (not item.parts or item.is_absolute() or ".." in item.parts or "\\" in entry.filename or
                        ":" in entry.filename or stat.S_ISLNK(entry.external_attr >> 16)):
                    raise ValueError("Unexpected archive path")
                if entry.is_dir():
                    continue
                if entry.filename in seen:
                    raise ValueError("Duplicate build input in the archives: " + entry.filename)
                seen.add(entry.filename)
                if name == "toolchain.zip" and not entry.filename.startswith("work/tools/"):
                    raise ValueError("Unexpected toolchain file")
                if name == "project.zip" and entry.filename.startswith("work/tools/"):
                    raise ValueError("Tools must be kept in the toolchain archive")
    DESTINATION.mkdir()
    try:
        for name in bundles:
            with zipfile.ZipFile(ROOT / name) as archive:
                for entry in archive.infolist():
                    target = DESTINATION.joinpath(*PurePosixPath(entry.filename).parts)
                    if entry.is_dir():
                        target.mkdir(parents=True, exist_ok=True)
                    else:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        with archive.open(entry) as source, target.open("xb") as output:
                            shutil.copyfileobj(source, output)
                        target.chmod(0o644)
        for binary in ("aapt2", "zipalign"):
            (DESTINATION / "work/tools/android-build-tools/android-16" / binary).chmod(0o755)
    except Exception:
        shutil.rmtree(DESTINATION, ignore_errors=True)
        raise
    print("Recovery project and pinned Android tools verified and unpacked.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, zipfile.BadZipFile) as error:
        print("ERROR: " + str(error), file=sys.stderr)
        raise SystemExit(1)
