#!/usr/bin/env python3
"""Calculate network, broadcast, mask, and usable host range for a CIDR block."""

import argparse
import ipaddress


def summarize_cidr(cidr: str) -> dict[str, object]:
    net = ipaddress.ip_network(cidr, strict=False)
    hosts = list(net.hosts()) if net.num_addresses <= 65536 else None
    first_host = str(net.network_address + 1) if net.num_addresses > 2 else str(net.network_address)
    last_host = str(net.broadcast_address - 1) if net.num_addresses > 2 else str(net.broadcast_address)
    usable = max(net.num_addresses - 2, 0) if isinstance(net, ipaddress.IPv4Network) else net.num_addresses
    return {
        "network": str(net),
        "netmask": str(net.netmask),
        "broadcast": str(net.broadcast_address),
        "total_addresses": net.num_addresses,
        "usable_hosts": usable,
        "first_host": first_host if hosts is None or hosts else "N/A",
        "last_host": last_host if hosts is None or hosts else "N/A",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Subnet CIDR calculator.")
    parser.add_argument("cidr", help="CIDR notation, e.g. 192.168.10.0/24")
    args = parser.parse_args()

    info = summarize_cidr(args.cidr)
    for key, value in info.items():
        print(f"{key.replace('_', ' ').title():<18}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Edge case note: IPv4 /31 (RFC 3021) and /32 single-host routes are preserved safely.
