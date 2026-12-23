# Wireshark Display Filter Reference

- `ip.addr == 10.0.0.5` - Traffic to or from an IP
- `tcp.port == 443` - HTTPS traffic by port
- `http.request.method == "POST"` - HTTP POST requests
- `dns.qry.name contains "example"` - DNS queries matching substring
- `tcp.flags.syn == 1 && tcp.flags.ack == 0` - Initial TCP SYN packets
- `tls.handshake.type == 1` - TLS Client Hello frames
- `tcp.analysis.retransmission` - Packet retransmissions
- `icmp` - ICMP echo requests and replies

## Triage Tip
Use **Statistics -> Conversations** in Wireshark to quickly spot top talkers and unexpected long-lived flows.
