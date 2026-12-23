# Phishing Detection Techniques

- **Sender Verification** - Check `From` vs `Reply-To`, plus SPF/DKIM/DMARC results.
- **Lookalike Domains** - Watch for typosquatting, punycode, and misleading subdomains.
- **Urgency Cues** - Flag threats of account suspension or unexpected wire requests.
- **Link Inspection** - Hover/defang URLs before opening; never trust anchor text alone.
- **Attachments** - Treat macro-enabled Office docs, ISO, and unexpected ZIPs cautiously.

## Reporting Workflow
1. Do not forward as inline text; export headers/`.eml` as attachment.
2. Run `tools/email_spoof_detector.py` for quick triage.
3. Defang any embedded URLs with `tools/ioc_extractor.py --defang`.
