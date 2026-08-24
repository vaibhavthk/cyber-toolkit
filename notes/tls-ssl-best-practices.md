# TLS/SSL Best Practices

- Disable SSLv3, TLS 1.0, and TLS 1.1; enforce **TLS 1.2+ (prefer TLS 1.3)**.
- Prefer AEAD cipher suites (AES-GCM, ChaCha20-Poly1305).
- Automate certificate renewals and monitor expiry at 30/14/7 days.
- Enable HSTS once HTTPS is fully deployed across subdomains.
