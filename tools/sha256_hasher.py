#!/usr/bin/env python3
"""Compute and verify SHA-256 checksums for files."""

import argparse
import hashlib
from pathlib import Path

CHUNK_SIZE = 65536


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(CHUNK_SIZE):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute SHA-256 hash of a file.")
    parser.add_argument("file", type=Path, help="Path to target file")
    parser.add_argument("--verify", help="Expected SHA-256 hex digest")
    args = parser.parse_args()

    if not args.file.is_file():
        print(f"Error: file not found: {args.file}")
        return 1

    actual = sha256_file(args.file)
    print(f"{actual}  {args.file}")

    if args.verify:
        match = actual.lower() == args.verify.strip().lower()
        print("MATCH" if match else "MISMATCH")
        return 0 if match else 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
