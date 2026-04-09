#!/usr/bin/env python3
"""Grab service banners over TCP with a short timeout."""

import argparse
import socket


def grab_banner(host: str, port: int, timeout: float = 2.0) -> str:
    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.settimeout(timeout)
        try:
            data = sock.recv(1024)
            return data.decode("utf-8", errors="replace").strip()
        except socket.timeout:
            return "(no banner returned)"


def main() -> int:
    parser = argparse.ArgumentParser(description="TCP banner grabber.")
    parser.add_argument("host", help="Target hostname or IP")
    parser.add_argument("port", type=int, help="Target TCP port")
    parser.add_argument("--timeout", type=float, default=2.0, help="Timeout in seconds")
    args = parser.parse_args()

    print(f"{args.host}:{args.port} -> {grab_banner(args.host, args.port, args.timeout)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
