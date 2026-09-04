# Container Security Checklist

- Use minimal base images (Alpine, distroless) and pin exact tags.
- Run containers as a non-root user.
- Drop unnecessary Linux capabilities (`--cap-drop=ALL`).
- Mount root filesystems read-only where possible.
- Scan images for CVEs in CI before pushing to registries.
