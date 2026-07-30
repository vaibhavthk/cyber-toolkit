#!/usr/bin/env python3
"""Build and verify a JSON SHA-256 file integrity manifest."""

import argparse
import hashlib
import json
from pathlib import Path


def hash_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(65536):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(directory: Path) -> dict[str, str]:
    manifest = {}
    for p in sorted(directory.rglob("*")):
        if p.is_file():
            manifest[str(p.relative_to(directory))] = hash_file(p)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Simple file integrity monitor.")
    parser.add_argument("directory", type=Path)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()

    current = build_manifest(args.directory)
    if not args.verify:
        args.manifest.write_text(json.dumps(current, indent=2), encoding="utf-8")
        print(f"Saved manifest with {len(current)} entries to {args.manifest}")
        return 0

    baseline = json.loads(args.manifest.read_text(encoding="utf-8"))
    for path, digest in current.items():
        if path not in baseline:
            print(f"[ADDED] {path}")
        elif baseline[path] != digest:
            print(f"[MODIFIED] {path}")
    for path in baseline:
        if path not in current:
            print(f"[DELETED] {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
