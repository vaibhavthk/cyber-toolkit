#!/usr/bin/env python3
"""Simple TCP connect port scanner for authorized testing."""

import argparse
import socket
from concurrent.futures import ThreadPoolExecutor

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080]


def scan_port(host: str, port: int, timeout: float) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="TCP connect port scanner.")
    parser.add_argument("host", help="Target hostname or IP")
    parser.add_argument("--ports", help="Comma-separated ports (default: common list)")
    parser.add_argument("--timeout", type=float, default=0.5, help="Socket timeout (s)")
    args = parser.parse_args()

    ports = [int(p) for p in args.ports.split(",")] if args.ports else COMMON_PORTS
    open_ports = []
    with ThreadPoolExecutor(max_workers=20) as pool:
        results = pool.map(lambda p: (p, scan_port(args.host, p, args.timeout)), ports)
        for port, is_open in results:
            if is_open:
                open_ports.append(port)

    print(f"Open ports on {args.host}: {open_ports or 'none found'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
