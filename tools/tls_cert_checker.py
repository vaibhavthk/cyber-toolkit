#!/usr/bin/env python3
"""Check TLS certificate expiry and subject details for a hostname."""

import argparse
import socket
import ssl
from datetime import datetime, timezone


def fetch_cert(host: str, port: int = 443) -> dict:
    ctx = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=5) as sock:
        with ctx.wrap_socket(sock, server_hostname=host) as tls:
            return tls.getpeercert()


def main() -> int:
    parser = argparse.ArgumentParser(description="Check remote TLS certificate expiry.")
    parser.add_argument("host")
    parser.add_argument("--port", type=int, default=443)
    args = parser.parse_args()

    cert = fetch_cert(args.host, args.port)
    not_after = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    days_left = (not_after - datetime.now(timezone.utc)).days
    print(f"Host:       {args.host}:{args.port}")
    print(f"Expires:    {not_after.isoformat()}")
    print(f"Days left:  {days_left}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
