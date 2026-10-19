# OWASP Top 10 Quick Reference

1. **Broken Access Control** — Enforce server-side authorization and deny by default.
2. **Cryptographic Failures** — Use TLS 1.2+/1.3, strong hashes (Argon2id/bcrypt), avoid hardcoded keys.
3. **Injection** — Use parameterized queries, strict input validation, and safe APIs.
4. **Insecure Design** — Perform threat modeling and enforce rate limits early.
5. **Security Misconfiguration** — Remove default creds, disable debug modes, harden headers.
6. **Vulnerable and Outdated Components** — Track SBOMs, pin versions, patch promptly.
7. **Identification and Authentication Failures** — Enforce MFA, lockout policies, secure sessions.
8. **Software and Data Integrity Failures** — Verify signatures and CI/CD pipelines.
9. **Security Logging and Monitoring Failures** — Log auth events, protect logs, alert on anomalies.
10. **Server-Side Request Forgery (SSRF)** — Allowlist outbound hosts and block metadata IPs.

## Quick Triage Tip
Pair OWASP Top 10 reviews with automated SAST, dependency scanning, and header checks (`tools/header_auditor.py`).
