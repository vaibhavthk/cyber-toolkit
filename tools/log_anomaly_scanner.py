#!/usr/bin/env python3
"""Scan web logs for common suspicious patterns using regex rules."""

import argparse
import re
from pathlib import Path

PATTERNS = {
    "path_traversal": re.compile(r"(\.\./|%2e%2e%2f)", re.IGNORECASE),
    "sql_injection": re.compile(r"(union\s+select|or\s+1=1|'--)", re.IGNORECASE),
    "xss_probe": re.compile(r"(<script|javascript:|onerror=)", re.IGNORECASE),
    "scanner_probe": re.compile(r"(wp-login\.php|\.env|phpmyadmin)", re.IGNORECASE),
}


def scan_lines(lines: list[str]) -> list[tuple[int, str, str]]:
    findings = []
    for idx, line in enumerate(lines, start=1):
        for rule, regex in PATTERNS.items():
            if regex.search(line):
                findings.append((idx, rule, line.strip()))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Regex-based web log anomaly scanner.")
    parser.add_argument("logfile", type=Path, help="Path to access log file")
    args = parser.parse_args()

    lines = args.logfile.read_text(encoding="utf-8", errors="ignore").splitlines()
    for lineno, rule, content in scan_lines(lines):
        print(f"[Line {lineno}] {rule}: {content}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
