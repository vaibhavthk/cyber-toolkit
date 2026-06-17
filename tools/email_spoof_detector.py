#!/usr/bin/env python3
"""Inspect raw email headers for common spoofing indicators."""

import argparse
import re
from email import policy
from email.parser import Parser
from pathlib import Path


def extract_domain(addr: str) -> str:
    match = re.search(r"@([A-Za-z0-9.-]+)", addr)
    return match.group(1).lower() if match else ""


def check_headers(raw: str) -> list[str]:
    msg = Parser(policy=policy.default).parsestr(raw)
    warnings = []
    from_dom = extract_domain(msg.get("From", ""))
    reply_dom = extract_domain(msg.get("Reply-To", ""))
    auth = msg.get("Authentication-Results", "").lower()

    if reply_dom and from_dom and reply_dom != from_dom:
        warnings.append(f"Domain mismatch: From ({from_dom}) != Reply-To ({reply_dom})")
    if "spf=fail" in auth or "spf=softfail" in auth:
        warnings.append("SPF check failed.")
    if "dkim=fail" in auth or "dkim=none" in auth:
        warnings.append("DKIM missing or failed.")
    if "dmarc=fail" in auth:
        warnings.append("DMARC check failed.")
    return warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect email header spoofing signs.")
    parser.add_argument("eml_file", type=Path, help="Path to .eml file")
    args = parser.parse_args()

    findings = check_headers(args.eml_file.read_text(encoding="utf-8", errors="ignore"))
    if not findings:
        print("No obvious spoofing indicators found.")
    else:
        for f in findings:
            print(f"[ALERT] {f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
