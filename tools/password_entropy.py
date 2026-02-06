#!/usr/bin/env python3
"""Estimate password entropy in bits and classify strength."""

import argparse
import getpass
import math
import string


def estimate_entropy(password: str) -> tuple[float, int]:
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)
    if any(c.isspace() for c in password):
        pool += 1
    if pool == 0 or not password:
        return 0.0, 0
    return len(password) * math.log2(pool), pool


def classify(bits: float) -> str:
    if bits < 28:
        return "Very Weak"
    if bits < 36:
        return "Weak"
    if bits < 60:
        return "Moderate"
    if bits < 80:
        return "Strong"
    return "Very Strong"


def main() -> int:
    parser = argparse.ArgumentParser(description="Password entropy strength meter.")
    parser.add_argument("-p", "--password", help="Password to check (prompts if omitted)")
    args = parser.parse_args()

    pw = args.password if args.password is not None else getpass.getpass("Password: ")
    bits, pool = estimate_entropy(pw)
    print(f"Length:   {len(pw)} chars")
    print(f"Pool:     {pool} chars")
    print(f"Entropy:  {bits:.2f} bits")
    print(f"Strength: {classify(bits)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
