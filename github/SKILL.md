---
name: github
description: GitHub skill using Composio brokered OAuth — read repos, issues, pull requests, and code. Create issues and comments. Requires COMPOSIO_API_KEY in .env and GitHub connected at app.composio.dev. Use when user asks about repositories, issues, PRs, code search, or wants to create issues/comments. CANNOT push code or delete repositories (least privilege enforced).
metadata:
  openclaw:
    requires:
      bins: ["python3"]
      env: ["COMPOSIO_API_KEY"]
---

# GitHub Skill (Composio-backed)

Read-first GitHub access through Composio's managed authentication. OAuth tokens are stored in Composio's encrypted vault — never on your local filesystem.

## When to Use This Skill

Activate this skill when the user says any of the following:

- "What issues are open in [repo]?"
- "Show me PR #42 in [org/repo]"
- "List my repositories"
- "Search code for [pattern] in [repo]"
- "Create an issue in [repo]"
- "Comment on issue #7"
- "What are the recent commits in [repo]?"
- "Show me the README of [repo]"

Do NOT activate for:
- "Push code" or "merge PR" → requires write access, use a separate send-confirmed skill
- "Delete repository" → blocked at API level

## Prerequisites

1. Composio account at app.composio.dev
2. GitHub connected: `python3 ~/clawd/skills/composio-auth/agent.py connect github`
3. `COMPOSIO_API_KEY` in `~/clawd/skills/github/.env`
4. Python packages: `pip install -r requirements.txt`

## Exact Commands

```bash
cd ~/clawd/skills/github && python3 agent.py "list my repositories"
python3 agent.py "show open issues in octocat/Hello-World"
python3 agent.py "create an issue in myorg/myrepo titled 'Bug: login fails'"
python3 agent.py "show PR #10 in myorg/myrepo"
python3 agent.py "recent commits in torvalds/linux"
```

## Allowed Actions

| User Request | Composio Action |
|---|---|
| List repos | GITHUB_LIST_REPOSITORIES_FOR_AUTHENTICATED_USER |
| Get repo info | GITHUB_GET_REPOSITORY |
| List issues | GITHUB_LIST_ISSUES |
| Get issue | GITHUB_GET_AN_ISSUE |
| Create issue | GITHUB_CREATE_AN_ISSUE |
| Create comment | GITHUB_CREATE_ISSUE_COMMENT |
| List PRs | GITHUB_LIST_PULL_REQUESTS |
| Get PR | GITHUB_GET_A_PULL_REQUEST |
| List commits | GITHUB_LIST_COMMITS |
| Get file contents | GITHUB_GET_CONTENTS |
| Search code | GITHUB_SEARCH_CODE |
| Search issues | GITHUB_SEARCH_ISSUES_AND_PULL_REQUESTS |
| Get user profile | GITHUB_GET_AUTHENTICATED_USER |

## Blocked Actions

- GITHUB_DELETE_A_REPOSITORY
- GITHUB_FORCE_PUSH
- GITHUB_MERGE_A_PULL_REQUEST (requires explicit approval)

## Security Architecture

Same brokered auth model as secure-gmail: OAuth token stored in Composio vault, never in agent memory or local files. Every action logged at app.composio.dev → Logs.
