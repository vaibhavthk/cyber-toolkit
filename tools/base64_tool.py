#!/usr/bin/env python3
"""Encode or decode Base64 strings from CLI or stdin."""

import argparse
import base64
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Base64 encode/decode utility.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("-e", "--encode", action="store_true", help="Encode input to Base64")
    mode.add_argument("-d", "--decode", action="store_true", help="Decode Base64 input")
    parser.add_argument("text", nargs="?", help="Input string (reads stdin if omitted)")
    args = parser.parse_args()

    raw = args.text if args.text is not None else sys.stdin.read().strip()
    try:
        if args.encode:
            print(base64.b64encode(raw.encode("utf-8")).decode("ascii"))
        else:
            print(base64.b64decode(raw, validate=True).decode("utf-8", errors="replace"))
    except ValueError as exc:
        print(f"Error: invalid Base64 input ({exc})", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
