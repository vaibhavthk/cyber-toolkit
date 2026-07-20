#!/usr/bin/env python3
"""Flag risky inbound firewall rules exposed to 0.0.0.0/0."""

import argparse
import csv
from pathlib import Path

SENSITIVE_PORTS = {"22", "23", "445", "1433", "3306", "3389", "5432", "6379"}


def audit_csv(path: Path) -> list[dict[str, str]]:
    risky = []
    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if (
                row.get("direction", "").lower() == "inbound"
                and row.get("action", "").upper() == "ALLOW"
                and row.get("source") == "0.0.0.0/0"
                and row.get("destination_port") in SENSITIVE_PORTS
            ):
                risky.append(row)
    return risky


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit firewall CSV rules.")
    parser.add_argument("csv_file", type=Path, help="Firewall rules CSV")
    args = parser.parse_args()

    flagged = audit_csv(args.csv_file)
    for rule in flagged:
        print(f"[RISKY] Rule {rule['id']}: {rule['protocol']} port {rule['destination_port']} open to 0.0.0.0/0")
    if not flagged:
        print("No high-risk inbound rules detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
