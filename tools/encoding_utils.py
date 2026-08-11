#!/usr/bin/env python3
"""Quick ROT13 and hex encode/decode helpers for CTF and triage work."""

import argparse
import codecs


def main() -> int:
    parser = argparse.ArgumentParser(description="ROT13 and hex converter.")
    parser.add_argument("mode", choices=["rot13", "to-hex", "from-hex"])
    parser.add_argument("text")
    args = parser.parse_args()

    if args.mode == "rot13":
        print(codecs.encode(args.text, "rot_13"))
    elif args.mode == "to-hex":
        print(args.text.encode("utf-8").hex())
    else:
        print(bytes.fromhex(args.text).decode("utf-8", errors="replace"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
