#!/usr/bin/env python3
"""Decode JWT header and payload without verifying the signature."""

import argparse
import base64
import json


def b64url_decode(segment: str) -> bytes:
    padding = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + padding)


def decode_jwt(token: str) -> tuple[dict, dict, str]:
    parts = token.strip().split(".")
    if len(parts) != 3:
        raise ValueError("JWT must have exactly 3 dot-separated parts.")
    header = json.loads(b64url_decode(parts[0]))
    payload = json.loads(b64url_decode(parts[1]))
    return header, payload, parts[2]


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect JWT header and payload.")
    parser.add_argument("token", help="JWT string")
    args = parser.parse_args()

    header, payload, signature = decode_jwt(args.token)
    print("Header:", json.dumps(header, indent=2))
    print("Payload:", json.dumps(payload, indent=2))
    print(f"Signature (truncated): {signature[:24]}...")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
