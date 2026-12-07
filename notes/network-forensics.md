# Network Forensics Quick Reference

- Preserve raw packet captures with SHA-256 hashes before analysis.
- Sync timeline analysis strictly in **UTC**.
- Inspect DNS queries, TLS SNI, and HTTP User-Agents for C2 beacons.
- Measure session duration, byte ratios, and periodic connection intervals.
- Correlate proxy/firewall logs with endpoint process IDs.

## Useful Command
`tshark -r capture.pcap -Y "dns.flags.response == 0" -T fields -e ip.src -e dns.qry.name`
