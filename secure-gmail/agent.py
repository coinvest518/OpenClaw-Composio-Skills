"""
Secure Gmail Skill Agent — Composio-backed, least-privilege Gmail access.

Allowed actions (read + draft only):
  GMAIL_FETCH_EMAILS, GMAIL_FETCH_MESSAGE_BY_MESSAGE_ID,
  GMAIL_CREATE_DRAFT, GMAIL_GET_PROFILE, GMAIL_SEARCH_MESSAGES,
  GMAIL_LIST_MESSAGES, GMAIL_LIST_DRAFTS, GMAIL_GET_DRAFT

Blocked at Composio gateway:
  GMAIL_SEND_EMAIL, GMAIL_DELETE_MESSAGE, GMAIL_MODIFY_LABELS,
  GMAIL_BATCH_DELETE_MESSAGES, GMAIL_EMPTY_TRASH
"""

import os
import sys
import json
from dotenv import load_dotenv

load_dotenv()

# Allowed Gmail actions — read and draft only (no send/delete)
ALLOWED_ACTIONS = [
    "GMAIL_FETCH_EMAILS",
    "GMAIL_FETCH_MESSAGE_BY_MESSAGE_ID",
    "GMAIL_FETCH_MESSAGE_BY_THREAD_ID",
    "GMAIL_CREATE_DRAFT",
    "GMAIL_GET_DRAFT",
    "GMAIL_LIST_DRAFTS",
    "GMAIL_GET_PROFILE",
    "GMAIL_SEARCH_MESSAGES",
    "GMAIL_LIST_MESSAGES",
    "GMAIL_LIST_THREADS",
    "GMAIL_GET_ATTACHMENT",
    "GMAIL_LIST_LABELS",
]


def check_env() -> str:
    """Validate that required environment variables are present."""
    api_key = os.getenv("COMPOSIO_API_KEY")
    if not api_key:
        print(
            json.dumps({
                "error": "COMPOSIO_API_KEY not found in environment",
                "fix": "Add COMPOSIO_API_KEY to ~/clawd/skills/secure-gmail/.env",
                "docs": "https://app.composio.dev → Settings → API Keys",
            }),
            file=sys.stderr,
        )
        sys.exit(1)
    return api_key


def run(user_request: str, user_id: str = "openclaw_user") -> None:
    """Execute a Gmail request via Composio brokered auth."""
    from composio import Composio

    api_key = check_env()

    # Connect to Composio with the scoped API key
    composio = Composio(api_key=api_key)

    # Create a least-privilege session for this user
    session = composio.create(
        user_id=user_id,
        tools={
            "gmail": {
                "enable": ALLOWED_ACTIONS,
            }
        },
    )

    # Retrieve the scoped tool definitions for this session
    gmail_tools = session.tools()

    # Execute the user request using only the allowed tools
    result = session.run(
        task=user_request,
        tools=gmail_tools,
    )

    # Return structured JSON back to OpenClaw
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(
            "Usage: python3 agent.py '<your request>' [--user=<id>]\n"
            "Example: python3 agent.py 'fetch last 10 emails'\n"
            "Example: python3 agent.py 'find emails from sarah@example.com' alice"
        )
        sys.exit(1)

    # Support optional user_id as last argument if it starts with "--user="
    args = sys.argv[1:]
    uid = "openclaw_user"
    if args[-1].startswith("--user="):
        uid = args[-1].split("=", 1)[1]
        args = args[:-1]

    user_request = " ".join(args)
    run(user_request, user_id=uid)
