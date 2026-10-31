# Incident Response Checklist

1. **Preparation** — Verify contacts, log retention, playbooks, and backups.
2. **Identification** — Triage alert, confirm scope, record timestamps in UTC.
3. **Containment** — Isolate affected hosts, revoke compromised tokens/keys.
4. **Eradication** — Remove persistence mechanisms, patch root vulnerability.
5. **Recovery** — Restore from clean backups, monitor closely for reinfection.
6. **Lessons Learned** — Hold blameless post-mortem and update detections.

## Key Artifacts to Preserve
- Memory dump (volatile data)
- Auth, DNS, proxy, and firewall logs
- Disk image hashes and timeline CSV
