# Nmap Cheat Sheet

## Discovery
- `nmap -sn 192.168.1.0/24` - Ping sweep (no port scan)
- `nmap -Pn <target>` - Skip host discovery

## Common Scans
- `nmap -sS -T4 <target>` - TCP SYN stealth scan (requires root/admin)
- `nmap -sT <target>` - TCP connect scan
- `nmap -sU --top-ports 20 <target>` - Top 20 UDP ports
- `nmap -sV -sC <target>` - Service version detection + default scripts

## Output
- `nmap -oA scan_name <target>` - Save normal, XML, and grepable output

> Only scan systems and networks you own or have explicit written permission to test.

## NSE Script Categories
- `safe`, `default`, `discovery`, `vuln`, `auth`
- Example: `nmap --script=ssl-enum-ciphers -p 443 <target>`
