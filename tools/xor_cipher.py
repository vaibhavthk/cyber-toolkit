#!/usr/bin/env python3
"""Simple repeating-key XOR cipher tool (educational use only)."""

import argparse


def xor_bytes(data: bytes, key: bytes) -> bytes:
    if not key:
        raise ValueError("Key must not be empty.")
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def main() -> int:
    parser = argparse.ArgumentParser(description="XOR cipher utility (hex output).")
    parser.add_argument("-k", "--key", required=True, help="Cipher key string")
    parser.add_argument("text", help="Plaintext string, or hex string with --from-hex")
    parser.add_argument("--from-hex", action="store_true", help="Treat input as hex bytes")
    args = parser.parse_args()

    key = args.key.encode("utf-8")
    data = bytes.fromhex(args.text) if args.from_hex else args.text.encode("utf-8")
    result = xor_bytes(data, key)
    if args.from_hex:
        print(result.decode("utf-8", errors="replace"))
    else:
        print(result.hex())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
