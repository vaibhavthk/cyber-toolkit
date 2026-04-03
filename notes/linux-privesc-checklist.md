# Linux Privilege Escalation Checklist

- OS & kernel version: `uname -a && cat /etc/os-release`
- Current privileges & sudo: `id && sudo -l`
- SUID/SGID binaries: `find / -perm -4000 -type f 2>/dev/null`
- Writable directories/files: `find /etc -writable 2>/dev/null`
- Scheduled tasks: `ls -la /etc/cron* && crontab -l`
- Listening internal services: `ss -tulnp`
- Environment variables & history for leaked secrets
