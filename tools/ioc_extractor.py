#!/usr/bin/env python3
"""Extract IPv4 addresses and URLs from text, with optional defanging."""

import argparse
import re
from pathlib import Path

IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
URL_RE = re.compile(r"https?://[^\s"'<>]+")


def defang(text: str) -> str:
    return text.replace("http://", "hxxp://").replace("https://", "hxxps://").replace(".", "[.]")


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract IOCs from unstructured text.")
    parser.add_argument("file", type=Path, help="Input text file")
    parser.add_argument("--defang", action="store_true", help="Defang extracted indicators")
    args = parser.parse_args()

    content = args.file.read_text(encoding="utf-8", errors="ignore")
    ips = sorted(set(IPV4_RE.findall(content)))
    urls = sorted(set(URL_RE.findall(content)))
    fmt = defang if args.defang else (lambda x: x)

    print("IPs:")
    for ip in ips:
        print(f"  - {fmt(ip)}")
    print("URLs:")
    for url in urls:
        print(f"  - {fmt(url)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
