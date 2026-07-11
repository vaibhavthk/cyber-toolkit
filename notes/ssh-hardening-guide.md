# SSH Hardening Guide

- Disable password authentication (`PasswordAuthentication no`).
- Disable direct root login (`PermitRootLogin no`).
- Use Ed25519 keys instead of legacy RSA/DSA keys.
- Restrict access with `AllowUsers` or `AllowGroups`.
- Add rate limiting / fail2ban on exposed SSH endpoints.
