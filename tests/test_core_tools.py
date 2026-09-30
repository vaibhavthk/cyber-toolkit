#!/usr/bin/env python3
"""Unit tests for core offline utilities in cyber-toolkit."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import cidr_calculator
import email_spoof_detector
import jwt_decoder
import password_entropy
import traversal_tester
import xor_cipher


class CoreToolTests(unittest.TestCase):
    def test_cidr_summary(self):
        info = cidr_calculator.summarize_cidr("192.168.10.0/24")
        self.assertEqual(info["network"], "192.168.10.0/24")
        self.assertEqual(info["usable_hosts"], 254)

    def test_password_entropy(self):
        weak_bits, _ = password_entropy.estimate_entropy("12345")
        strong_bits, _ = password_entropy.estimate_entropy("Tr0ub4dor&3!Horse")
        self.assertLess(weak_bits, strong_bits)

    def test_xor_roundtrip(self):
        plain = b"cyber-toolkit"
        key = b"k3y"
        self.assertEqual(xor_cipher.xor_bytes(xor_cipher.xor_bytes(plain, key), key), plain)

    def test_jwt_decoder(self):
        token = (ROOT / "data" / "sample_jwt.txt").read_text(encoding="utf-8").strip()
        header, payload, _ = jwt_decoder.decode_jwt(token)
        self.assertEqual(header["alg"], "HS256")
        self.assertEqual(payload["role"], "analyst")

    def test_traversal_blocker(self):
        self.assertFalse(traversal_tester.is_safe_path(Path("/srv/data"), "../../etc/passwd"))
        self.assertTrue(traversal_tester.is_safe_path(Path("/srv/data"), "reports/q1.txt"))

    def test_email_spoof_detector(self):
        raw = (ROOT / "data" / "sample_email.eml").read_text(encoding="utf-8")
        alerts = email_spoof_detector.check_headers(raw)
        self.assertTrue(any("Domain mismatch" in a for a in alerts))


if __name__ == "__main__":
    unittest.main()
