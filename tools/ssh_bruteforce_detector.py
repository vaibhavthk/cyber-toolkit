#!/usr/bin/env python3
"""Detect potential SSH brute-force attempts from auth.log files."""

import argparse
import re
from collections import Counter
from pathlib import Path

FAILED_RE = re.compile(
    r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\d+\.\d+\.\d+\.\d+)"
)


def analyze_log(path: Path, threshold: int) -> list[tuple[str, int]]:
    counts: Counter[str] = Counter()
    with path.open("r", encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            match = FAILED_RE.search(line)
            if match:
                counts[match.group("ip")] += 1
    return [(ip, n) for ip, n in counts.most_common() if n >= threshold]


def main() -> int:
    parser = argparse.ArgumentParser(description="Flag IPs exceeding failed SSH login threshold.")
    parser.add_argument("logfile", type=Path, help="Path to auth.log file")
    parser.add_argument("-t", "--threshold", type=int, default=5, help="Alert threshold (default: 5)")
    args = parser.parse_args()

    flagged = analyze_log(args.logfile, args.threshold)
    if not flagged:
        print("No IPs exceeded the threshold.")
        return 0

    print(f"Flagged IPs (>= {args.threshold} failed attempts):")
    for ip, count in flagged:
        print(f"  {ip:<16} {count} failed attempts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
