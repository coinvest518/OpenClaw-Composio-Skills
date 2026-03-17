---
name: composio-auth
description: Manage Composio OAuth connections for AI agents — initiate auth flows, check connection status, list connected accounts, and disconnect services. Use when the user wants to connect or disconnect a third-party service (Gmail, GitHub, Slack, Notion, Google Calendar, etc.) via Composio. Requires COMPOSIO_API_KEY in .env. Do NOT use for executing tool actions — only for managing the connections themselves.
metadata:
  openclaw:
    requires:
      bins: ["python3"]
      env: ["COMPOSIO_API_KEY"]
---

# Composio Auth Manager Skill

Central auth management for all Composio-backed skills. Handles the full OAuth lifecycle so users can connect or revoke any of the 250+ supported services without touching credentials directly.

## When to Use This Skill

Activate this skill when the user says any of the following:

- "Connect my GitHub / Gmail / Slack / Notion / Google Calendar account"
- "Check if GitHub is connected"
- "List my connected accounts"
- "Disconnect Slack from my agent"
- "Re-authorize Gmail — it says token expired"
- "Show me what services are connected"
- "Add a new connection for [service]"

Do NOT activate for:
- Actually reading emails or GitHub repos → use the corresponding skill
- Composio API key setup → user must do that manually via app.composio.dev

## Prerequisites

1. Composio account at app.composio.dev (free tier works)
2. `COMPOSIO_API_KEY` set in `~/clawd/skills/composio-auth/.env`
3. Python packages installed: `pip install -r requirements.txt`

## Exact Commands

### Initiate OAuth connection for a service
```bash
cd ~/clawd/skills/composio-auth && python3 agent.py connect gmail
```
```bash
python3 agent.py connect github
```
```bash
python3 agent.py connect slack
```

### Check status of a connected account
```bash
python3 agent.py status gmail
```

### List all connected accounts
```bash
python3 agent.py list
```

### Disconnect a service
```bash
python3 agent.py disconnect github
```

### Per-user connections (multi-user agents)
```bash
python3 agent.py connect gmail --user=alice
python3 agent.py list --user=alice
```

## Supported Services (examples)

| Service | Slug | Auth Type |
|---|---|---|
| Gmail | `gmail` | OAuth 2.0 |
| GitHub | `github` | OAuth 2.0 |
| Slack | `slack` | OAuth 2.0 |
| Notion | `notion` | OAuth 2.0 |
| Google Calendar | `googlecalendar` | OAuth 2.0 |
| Linear | `linear` | OAuth 2.0 |
| Jira | `jira` | OAuth 2.0 |
| HubSpot | `hubspot` | OAuth 2.0 |

Run `python3 agent.py services` to see the full list from your Composio account.

## Output Format

### connect
```
🔗 Auth URL for gmail:
https://backend.composio.dev/api/v1/auth/...

Open this URL in your browser to complete the OAuth flow.
After authorizing, run: python3 agent.py status gmail
```

### list
```
✅ Connected accounts (3):
1. gmail      — alice@example.com   — active
2. github     — alice-gh            — active
3. slack      — alice-slack         — active
```

### status
```
✅ gmail is connected (alice@example.com) — last used: 2025-03-01
```

### disconnect
```
🗑️ gmail disconnected successfully.
```

## Error Handling

| Error | Cause | Fix |
|---|---|---|
| `COMPOSIO_API_KEY not found` | Missing .env key | Add key to .env file |
| `Service not found` | Wrong slug | Run `list services` to see valid slugs |
| `Connection already active` | Already connected | Run `status` to verify |
| `Token expired` | OAuth refresh failed | Run `connect` again to re-authorize |

## Security Notes

- OAuth tokens are stored in Composio's encrypted vault — never on your filesystem.
- Revoke access instantly via `disconnect` or via app.composio.dev → Connected Accounts.
- All auth operations are logged in Composio dashboard with timestamps.
