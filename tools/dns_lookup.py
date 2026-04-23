#!/usr/bin/env python3
"""Resolve hostname IPv4/IPv6 addresses using the system resolver."""

import argparse
import socket


def resolve_host(hostname: str) -> dict[str, list[str]]:
    ipv4, ipv6 = set(), set()
    for family, _, _, _, sockaddr in socket.getaddrinfo(hostname, None):
        ip = sockaddr[0]
        if family == socket.AF_INET:
            ipv4.add(ip)
        elif family == socket.AF_INET6:
            ipv6.add(ip)
    return {"A": sorted(ipv4), "AAAA": sorted(ipv6)}


def main() -> int:
    parser = argparse.ArgumentParser(description="DNS A/AAAA lookup helper.")
    parser.add_argument("hostname", help="Domain name to resolve")
    args = parser.parse_args()

    try:
        records = resolve_host(args.hostname)
    except socket.gaierror as exc:
        print(f"Resolution failed: {exc}")
        return 1

    for rtype, values in records.items():
        print(f"{rtype}: {', '.join(values) if values else 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
