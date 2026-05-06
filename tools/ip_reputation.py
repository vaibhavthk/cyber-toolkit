#!/usr/bin/env python3
"""Check IP addresses against a local reputation blacklist file."""

import argparse
import ipaddress
from pathlib import Path


def load_blacklist(path: Path) -> set[str]:
    entries = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            entries.add(str(ipaddress.ip_address(line)))
    return entries


def main() -> int:
    parser = argparse.ArgumentParser(description="Local IP blacklist checker.")
    parser.add_argument("blacklist", type=Path, help="Path to blacklist IP file")
    parser.add_argument("ips", nargs="+", help="One or more IP addresses to check")
    args = parser.parse_args()

    blocked = load_blacklist(args.blacklist)
    for raw_ip in args.ips:
        ip = str(ipaddress.ip_address(raw_ip))
        status = "LISTED" if ip in blocked else "CLEAN"
        print(f"{ip:<16} {status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
