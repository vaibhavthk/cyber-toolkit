#!/usr/bin/env python3
"""Evaluate whether path normalization safely blocks traversal payloads."""

import argparse
import urllib.parse
from pathlib import Path


def is_safe_path(base_dir: Path, user_input: str) -> bool:
    decoded = urllib.parse.unquote(user_input)
    if "\x00" in decoded:
        return False
    base = base_dir.resolve()
    target = (base / decoded).resolve()
    try:
        target.relative_to(base)
        return True
    except ValueError:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Test path traversal payloads safely.")
    parser.add_argument("payload_file", type=Path, help="File with one payload per line")
    parser.add_argument("--base", type=Path, default=Path("/var/app/uploads"))
    args = parser.parse_args()

    for payload in args.payload_file.read_text(encoding="utf-8").splitlines():
        payload = payload.strip()
        if not payload:
            continue
        result = "ALLOWED" if is_safe_path(args.base, payload) else "BLOCKED"
        print(f"[{result}] {payload}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
