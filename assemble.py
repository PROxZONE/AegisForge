#!/usr/bin/env python3
"""Materialize the complete AegisForge source from the verified publication archive."""
import base64
import hashlib
import io
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path

EXPECTED_SHA256 = "11f437e2020c8a544e6254db6b13ddda8beaeb069ab585baacac71253b958d27"
UPSTREAM = "https://github.com/elementalsouls/Claude-BugHunter.git"


def main() -> None:
    repo = Path(__file__).resolve().parent
    chunks = sorted((repo / ".github" / "bootstrap").glob("part*.b64"))
    if len(chunks) != 8:
        raise RuntimeError(f"Expected 8 archive chunks, found {len(chunks)}")
    encoded = "".join(path.read_text(encoding="ascii").strip() for path in chunks)
    payload = base64.b64decode(encoded)
    actual = hashlib.sha256(payload).hexdigest()
    if actual != EXPECTED_SHA256:
        raise RuntimeError(f"Archive hash mismatch: {actual}")
    with tempfile.TemporaryDirectory(prefix="aegisforge-upstream-") as directory:
        upstream = Path(directory) / "upstream"
        subprocess.run(["git", "clone", "--depth", "1", "--branch", "v2.1.1", UPSTREAM, str(upstream)], check=True)
        for source in upstream.rglob("*"):
            relative = source.relative_to(upstream)
            if ".git" in relative.parts:
                continue
            destination = repo / relative
            if source.is_dir():
                destination.mkdir(parents=True, exist_ok=True)
            elif source.is_file():
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, destination)
    with tarfile.open(fileobj=io.BytesIO(payload), mode="r:xz") as archive:
        archive.extractall(repo, filter="data")
    print("AegisForge source assembled successfully.")
    print("Next: python3 -m aegisforge demo && make test")


if __name__ == "__main__":
    main()
