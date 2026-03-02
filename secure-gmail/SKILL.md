---
name: secure-gmail
description: Read emails, search inbox, and create drafts using Composio managed authentication. Use when user asks to check emails, read mail, search inbox, or draft replies. CANNOT send or delete emails (least privilege enforced by Composio).
metadata:
  moltbot:
    requires:
      bins: ["python3"]
      env: ["COMPOSIO_API_KEY"]
---

# Secure Gmail Skill

Gmail access via Composio brokered auth.
The agent never sees your raw OAuth tokens.
