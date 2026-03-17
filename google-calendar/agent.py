"""
Google Calendar Skill Agent — Composio-backed Calendar access.

Allowed actions (read + create/update events):
  GOOGLECALENDAR_LIST_EVENTS, GOOGLECALENDAR_GET_EVENT,
  GOOGLECALENDAR_CREATE_EVENT, GOOGLECALENDAR_UPDATE_EVENT,
  GOOGLECALENDAR_DELETE_EVENT, GOOGLECALENDAR_LIST_CALENDARS,
  GOOGLECALENDAR_GET_CALENDAR, GOOGLECALENDAR_QUICK_ADD,
  GOOGLECALENDAR_FIND_TIME_SLOTS
"""

import os
import sys
import json
from dotenv import load_dotenv

load_dotenv()

ALLOWED_ACTIONS = [
    "GOOGLECALENDAR_LIST_EVENTS",
    "GOOGLECALENDAR_GET_EVENT",
    "GOOGLECALENDAR_CREATE_EVENT",
    "GOOGLECALENDAR_UPDATE_EVENT",
    "GOOGLECALENDAR_DELETE_EVENT",
    "GOOGLECALENDAR_LIST_CALENDARS",
    "GOOGLECALENDAR_GET_CALENDAR",
    "GOOGLECALENDAR_QUICK_ADD",
    "GOOGLECALENDAR_FIND_TIME_SLOTS",
    "GOOGLECALENDAR_GET_FREEBUSY",
]


def check_env() -> str:
    api_key = os.getenv("COMPOSIO_API_KEY")
    if not api_key:
        print(
            json.dumps({
                "error": "COMPOSIO_API_KEY not found in environment",
                "fix": "Add COMPOSIO_API_KEY to ~/clawd/skills/google-calendar/.env",
                "docs": "https://app.composio.dev → Settings → API Keys",
            }),
            file=sys.stderr,
        )
        sys.exit(1)
    return api_key


def run(user_request: str, user_id: str = "openclaw_user") -> None:
    """Execute a Google Calendar request via Composio brokered auth."""
    from composio import Composio

    api_key = check_env()
    composio = Composio(api_key=api_key)

    session = composio.create(
        user_id=user_id,
        tools={
            "googlecalendar": {
                "enable": ALLOWED_ACTIONS,
            }
        },
    )

    cal_tools = session.tools()

    result = session.run(
        task=user_request,
        tools=cal_tools,
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(
            "Usage: python3 agent.py '<your request>' [--user=<id>]\n"
            "Example: python3 agent.py \"what's on my calendar today\"\n"
            "Example: python3 agent.py 'create event: Team Sync on Friday at 10am'"
        )
        sys.exit(1)

    args = sys.argv[1:]
    uid = "openclaw_user"
    if args[-1].startswith("--user="):
        uid = args[-1].split("=", 1)[1]
        args = args[:-1]

    user_request = " ".join(args)
    run(user_request, user_id=uid)
