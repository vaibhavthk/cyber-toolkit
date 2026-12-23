# Cloud Security Misconfiguration Guide

- **Public Object Storage** - Block public ACLs and enforce bucket policies.
- **Over-permissive IAM** - Apply least privilege; avoid `*:*` wildcard roles.
- **Exposed Management Ports** - Never leave SSH/RDP open to `0.0.0.0/0`.
- **Unencrypted Data at Rest** - Enable KMS encryption on disks, DBs, and snapshots.
- **Missing Audit Logs** - Turn on CloudTrail / Activity Logs across all regions.
- **Leaked Instance Metadata** - Require IMDSv2 / token-based metadata access.

## Quick Audit Routine
Review IAM access keys older than 90 days and enforce MFA on all root/admin accounts.
