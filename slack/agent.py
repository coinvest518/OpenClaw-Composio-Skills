"""
Slack Skill Agent — Composio-backed Slack access.

Allowed actions:
  SLACK_LIST_CHANNELS, SLACK_GET_CHANNEL, SLACK_GET_MESSAGES,
  SLACK_SEARCH_MESSAGES, SLACK_SEND_MESSAGE, SLACK_GET_USER,
  SLACK_LIST_USERS, SLACK_LIST_CONVERSATIONS, SLACK_GET_CONVERSATION_HISTORY

Note: SLACK_SEND_MESSAGE is included but callers should always confirm
      with the user before sending (show destination + content first).
"""

import os
import sys
import json
from dotenv import load_dotenv

load_dotenv()

ALLOWED_ACTIONS = [
    "SLACK_LIST_CHANNELS",
    "SLACK_GET_CHANNEL",
    "SLACK_GET_MESSAGES",
    "SLACK_SEARCH_MESSAGES",
    "SLACK_SEND_MESSAGE",
    "SLACK_GET_USER",
    "SLACK_LIST_USERS",
    "SLACK_LIST_CONVERSATIONS",
    "SLACK_GET_CONVERSATION_HISTORY",
    "SLACK_GET_WORKSPACE_INFO",
]


def check_env() -> str:
    api_key = os.getenv("COMPOSIO_API_KEY")
    if not api_key:
        print(
            json.dumps({
                "error": "COMPOSIO_API_KEY not found in environment",
                "fix": "Add COMPOSIO_API_KEY to ~/clawd/skills/slack/.env",
                "docs": "https://app.composio.dev → Settings → API Keys",
            }),
            file=sys.stderr,
        )
        sys.exit(1)
    return api_key


def run(user_request: str, user_id: str = "openclaw_user") -> None:
    """Execute a Slack request via Composio brokered auth."""
    from composio import Composio

    api_key = check_env()
    composio = Composio(api_key=api_key)

    session = composio.create(
        user_id=user_id,
        tools={
            "slack": {
                "enable": ALLOWED_ACTIONS,
            }
        },
    )

    slack_tools = session.tools()

    result = session.run(
        task=user_request,
        tools=slack_tools,
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(
            "Usage: python3 agent.py '<your request>' [--user=<id>]\n"
            "Example: python3 agent.py 'list channels'\n"
            "Example: python3 agent.py 'read last 10 messages in general'"
        )
        sys.exit(1)

    args = sys.argv[1:]
    uid = "openclaw_user"
    if args[-1].startswith("--user="):
        uid = args[-1].split("=", 1)[1]
        args = args[:-1]

    user_request = " ".join(args)
    run(user_request, user_id=uid)
