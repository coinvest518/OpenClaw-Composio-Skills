[![GitHub Stars](https://img.shields.io/github/stars/coinvest518/OpenClaw-Composio-Skills?style=social)](https://github.com/coinvest518/OpenClaw-Composio-Skills/stargazers)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](#)

# OpenClaw × Composio — Full Skill Suite

A complete, production-ready collection of OpenClaw skills powered by [Composio](https://app.composio.dev) brokered authentication. AI agents gain access to Gmail, GitHub, Slack, and Google Calendar without ever touching raw OAuth tokens.

---

## 🗂️ Skills in this Suite

| Skill | Folder | What it does |
|---|---|---|
| **Composio Auth Manager** | `composio-auth/` | Connect / disconnect / check status of any Composio-supported service |
| **Secure Gmail** | `secure-gmail/` | Read emails, search inbox, create drafts — no send/delete |
| **GitHub** | `github/` | Read repos, issues, PRs; create issues and comments |
| **Slack** | `slack/` | Read channels/messages, send messages (with confirmation) |
| **Google Calendar** | `google-calendar/` | Read events, check availability, create/update events |

---

## 🔐 How the Security Works

```
WITHOUT Composio (dangerous):
  Raw OAuth token → .env on disk → agent reads it → malicious prompt can steal it ❌

WITH Composio (safe):
  OAuth token → Composio encrypted vault
  Agent holds only a reference ID (connected_account_id)
  Every call: OpenClaw agent → Composio → Target API
  Token never enters agent memory or local filesystem ✅
  Every action logged in Composio dashboard with timestamp ✅
  Access revocable instantly via Composio dashboard kill switch ✅
```

---

## 📋 Prerequisites (one-time setup)

1. **Node.js 18+** — [nodejs.org](https://nodejs.org/)
2. **Python 3.10+** — [python.org](https://python.org/)
3. **OpenClaw** — `npm install -g openclaw`
4. **Composio account** — [app.composio.dev](https://app.composio.dev) (free tier available)
5. **Python deps** — `pip install -r requirements.txt`

---

## 🚀 Quick Start

### Step 1 — Copy skills to OpenClaw directory

```bash
cp -r composio-auth secure-gmail github slack google-calendar ~/clawd/skills/
```

### Step 2 — Add your Composio API key to each skill

```bash
# Repeat for each skill folder
cd ~/clawd/skills/composio-auth
cp .env.sample .env
# Edit .env and paste: COMPOSIO_API_KEY=comp_xxx
```

Or use a single shared `.env`:

```bash
echo "COMPOSIO_API_KEY=comp_xxx" > ~/clawd/skills/.env
# Then symlink into each skill folder:
for dir in composio-auth secure-gmail github slack google-calendar; do
  ln -s ~/clawd/skills/.env ~/clawd/skills/$dir/.env
done
```

### Step 3 — Connect your accounts

Use the `composio-auth` skill to connect services via their OAuth flows:

```bash
cd ~/clawd/skills/composio-auth

# Connect Gmail
python3 agent.py connect gmail
# → Open the printed URL in your browser, authorize, then come back

# Connect GitHub
python3 agent.py connect github

# Connect Slack
python3 agent.py connect slack

# Connect Google Calendar
python3 agent.py connect googlecalendar

# Verify everything is connected
python3 agent.py list
```

### Step 4 — Restart OpenClaw

```bash
openclaw gateway restart
openclaw skills list   # all five skills should appear
```

---

## 📦 Skill Details

### composio-auth

Manage OAuth connections for any Composio-supported service.

```bash
python3 ~/clawd/skills/composio-auth/agent.py connect gmail
python3 ~/clawd/skills/composio-auth/agent.py status github
python3 ~/clawd/skills/composio-auth/agent.py list
python3 ~/clawd/skills/composio-auth/agent.py disconnect slack
python3 ~/clawd/skills/composio-auth/agent.py services   # full service list
```

### secure-gmail

Read-only + draft Gmail access. **Cannot send or delete.**

```bash
python3 ~/clawd/skills/secure-gmail/agent.py "fetch last 10 emails"
python3 ~/clawd/skills/secure-gmail/agent.py "find emails from sarah@example.com"
python3 ~/clawd/skills/secure-gmail/agent.py "draft a reply to the budget email"
```

### github

Read repos/issues/PRs, create issues and comments.

```bash
python3 ~/clawd/skills/github/agent.py "list my repositories"
python3 ~/clawd/skills/github/agent.py "show open issues in myorg/myrepo"
python3 ~/clawd/skills/github/agent.py "create issue: Fix login bug in myorg/myrepo"
```

### slack

Read channels and messages, send with explicit confirmation.

```bash
python3 ~/clawd/skills/slack/agent.py "list channels"
python3 ~/clawd/skills/slack/agent.py "read last 10 messages in general"
python3 ~/clawd/skills/slack/agent.py "send 'build passed' to channel devops"
```

### google-calendar

Read events, check availability, create and update events.

```bash
python3 ~/clawd/skills/google-calendar/agent.py "what's on my calendar today"
python3 ~/clawd/skills/google-calendar/agent.py "am I free Friday at 2pm"
python3 ~/clawd/skills/google-calendar/agent.py "create event: Team Sync Friday 10am 1hr"
```

---

## 📁 Repository Structure

```
OpenClaw-Composio-Skills/
├── requirements.txt              ← shared Python deps
├── composio-auth/
│   ├── SKILL.md                  ← OpenClaw skill metadata + instructions
│   ├── agent.py                  ← connect / status / list / disconnect
│   ├── requirements.txt
│   └── .env.sample
├── secure-gmail/
│   ├── SKILL.md
│   ├── GMAIL_TOOL_SLUGS.md       ← full list of available Gmail slugs
│   ├── agent.py
│   ├── requirements.txt
│   └── .env.sample
├── github/
│   ├── SKILL.md
│   ├── agent.py
│   ├── requirements.txt
│   └── .env.sample
├── slack/
│   ├── SKILL.md
│   ├── agent.py
│   ├── requirements.txt
│   └── .env.sample
└── google-calendar/
    ├── SKILL.md
    ├── agent.py
    ├── requirements.txt
    └── .env.sample
```

---

## 🔒 Security Architecture (all skills)

1. User connects a service via OAuth at `app.composio.dev`
2. Composio stores `access_token` + `refresh_token` in encrypted vault
3. OpenClaw receives only a `connected_account_id` reference
4. Every API call: `OpenClaw → Composio → Target API`
5. Raw credentials never enter agent memory or local filesystem
6. Every call logged in Composio dashboard (timestamp, action, result)
7. Access revocable instantly via Composio dashboard kill switch

**Attack vectors mitigated:**
- Prompt injection stealing credentials (token not local)
- Context window leaks exposing OAuth tokens (token not in memory)
- Malicious skills reading credential files (nothing to read)

---

## 🔗 Quick Links

- [OpenClaw](https://docs.openclaw.ai)
- [Composio](https://app.composio.dev)
- [Composio Docs](https://docs.composio.dev)
- [Composio Python SDK](https://pypi.org/project/composio/)

