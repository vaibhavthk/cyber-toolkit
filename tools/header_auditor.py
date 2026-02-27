#!/usr/bin/env python3
"""Audit HTTP response headers for common security best practices."""

import argparse
import json
import urllib.request
from pathlib import Path

REQUIRED_HEADERS = {
    "Strict-Transport-Security": "Protects against protocol downgrade attacks.",
    "Content-Security-Policy": "Mitigates XSS and data injection.",
    "X-Frame-Options": "Prevents clickjacking.",
    "X-Content-Type-Options": "Disables MIME-type sniffing.",
    "Referrer-Policy": "Limits referrer leakage.",
    "Permissions-Policy": "Restricts browser feature access.",
}


def audit_headers(headers: dict[str, str]) -> tuple[list[str], list[tuple[str, str]]]:
    lower = {k.lower(): v for k, v in headers.items()}
    present, missing = [], []
    for name, desc in REQUIRED_HEADERS.items():
        if name.lower() in lower:
            present.append(f"{name}: {lower[name.lower()]}")
        else:
            missing.append((name, desc))
    return present, missing


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit HTTP security headers.")
    parser.add_argument("--url", help="Target HTTP/HTTPS URL")
    parser.add_argument("--json-file", type=Path, help="Offline JSON file with 'headers' object")
    args = parser.parse_args()

    if args.json_file:
        data = json.loads(args.json_file.read_text(encoding="utf-8"))
        headers = data.get("headers", data)
    elif args.url:
        req = urllib.request.Request(args.url, method="HEAD")
        with urllib.request.urlopen(req, timeout=5) as resp:
            headers = dict(resp.headers.items())
    else:
        parser.error("Provide either --url or --json-file.")

    present, missing = audit_headers(headers)
    print("Present headers:")
    for item in present:
        print(f"  [OK] {item}")
    print("\nMissing headers:")
    for name, desc in missing:
        print(f"  [MISSING] {name} — {desc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
