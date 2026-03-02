[![GitHub Stars](https://img.shields.io/github/stars/coinvest518/OpenClaw-Composio-Skills?style=social)](https://github.com/coinvest518/OpenClaw-Composio-Skills/stargazers)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](#)

Secure Gmail (Composio + OpenClaw Skill)

Gmail access via Composio brokered auth. The agent never sees your raw OAuth tokens.

Quick links
- OpenClaw: https://github.com/openclaw
- Composio: https://app.composio.dev
- Node.js: https://nodejs.org/
- Python: https://python.org/

## 📋 Full checklist (before installing the skill)
1. Node.js 18+ (install from nodejs.org)
2. Python 3.10+ (install from python.org)
3. OpenClaw installed: `npm install -g openclaw`
4. Composio account: https://app.composio.dev (free tier available)
5. Gmail connected in Composio dashboard: Connected Accounts → Gmail → Connect → OAuth flow

## Installing the skill
1. Copy `secure-gmail/` folder to your OpenClaw skills directory (example: `~/clawd/skills/`).
2. Install Python deps: `pip install python-dotenv composio`
3. Create `.env` from the included `.env.sample` and paste your Composio API key.
4. Restart OpenClaw gateway: `openclaw gateway restart`
5. Verify: `openclaw skills list | grep secure-gmail` (should appear)

## 🔐 How the security works (simple)
WITHOUT Composio (dangerous):
- Your Gmail token sits in `.env` → agent reads it → malicious email can steal it ❌

WITH Composio (safe):
- Your Gmail token is stored in Composio vault (not your machine).
- The agent uses a reference ID with Composio; Composio calls Gmail on your behalf.
- Your real token never touches the agent's environment ✅

## Folder structure (final)
```
~/clawd/skills/
└── secure-gmail/
    ├── SKILL.md    ← OpenClaw reads this to know when to activate
    ├── agent.py    ← Composio logic lives here
    └── .env.sample ← ONLY your Composio API key goes here (sample)
```

## Capabilities
- Fetch and list emails
- Read specific email content
- Search inbox
- Create email drafts
- Get profile info

## Restrictions (enforced at Composio API level)
- CANNOT send emails
- CANNOT delete emails
- CANNOT modify labels

## Usage
When a user asks about emails or drafting:

1. Run the agent:
```bash
cd ~/clawd/skills/secure-gmail && python3 agent.py "<user request>"
```
2. Parse the JSON response and present results clearly.
3. If creating a draft, confirm it was SAVED (not sent).

## Examples
- "Check my latest emails" → fetch recent emails
- "What did Sarah send me?" → search and fetch
- "Draft a reply to the budget email" → create draft only
- "Summarize unread emails" → fetch and summarize

## Files added by this package
- `secure-gmail/.env.sample` — shows `COMPOSIO_API_KEY` placeholder
- `secure-gmail/SKILL.md` — metadata for OpenClaw
- `secure-gmail/agent.py` — minimal agent example using Composio
