# SIEM Correlation Rule Ideas

- 10+ failed SSH logins followed by 1 successful login from the same IP within 5 minutes.
- New admin user created outside change window.
- Encoded PowerShell execution spawning network connections.
- Multiple 403/404 requests with traversal/SQLi signatures from one client.
- Outbound traffic spike to newly registered domains.
