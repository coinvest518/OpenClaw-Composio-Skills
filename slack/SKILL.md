---
name: slack
description: Slack skill using Composio brokered OAuth — read channels, list messages, and send messages to channels or DMs. Requires COMPOSIO_API_KEY in .env and Slack connected at app.composio.dev. Use when user asks to check Slack, read messages, search conversations, or post to a channel. Requires explicit user confirmation before sending any message.
metadata:
  openclaw:
    requires:
      bins: ["python3"]
      env: ["COMPOSIO_API_KEY"]
---

# Slack Skill (Composio-backed)

Slack access through Composio's managed authentication. OAuth tokens stored in Composio vault — never on your local filesystem.

## When to Use This Skill

Activate this skill when the user says:

- "Check my Slack messages"
- "What's in the #general channel?"
- "Search Slack for messages about [topic]"
- "Send a message to #devops: deployment done"
- "List Slack channels"
- "Get unread messages in [channel]"
- "DM @alice: meeting pushed to 3pm"

⚠️ Always confirm with the user before sending — show the draft message and destination first.

Do NOT activate for:
- "Delete Slack messages" → use admin tools
- "Create Slack workspace" → not supported

## Prerequisites

1. Composio account at app.composio.dev
2. Slack connected: `python3 ~/clawd/skills/composio-auth/agent.py connect slack`
3. `COMPOSIO_API_KEY` in `~/clawd/skills/slack/.env`
4. Python packages: `pip install -r requirements.txt`

## Exact Commands

```bash
cd ~/clawd/skills/slack && python3 agent.py "list channels"
python3 agent.py "read last 10 messages in general"
python3 agent.py "search messages about deployment"
python3 agent.py "send 'build passed' to channel devops"
```

## Allowed Actions

| User Request | Composio Action |
|---|---|
| List channels | SLACK_LIST_CHANNELS |
| Get channel info | SLACK_GET_CHANNEL |
| Read messages | SLACK_GET_MESSAGES |
| Search messages | SLACK_SEARCH_MESSAGES |
| Send message | SLACK_SEND_MESSAGE |
| Get user info | SLACK_GET_USER |
| List workspace users | SLACK_LIST_USERS |

## Security Architecture

Brokered auth: Slack OAuth token in Composio vault. Agent never sees the raw token. All calls logged at app.composio.dev → Logs.
