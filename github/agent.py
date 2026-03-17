"""
GitHub Skill Agent — Composio-backed, least-privilege GitHub access.

Allowed actions (read + create issues/comments):
  GITHUB_LIST_REPOSITORIES_FOR_AUTHENTICATED_USER,
  GITHUB_GET_REPOSITORY, GITHUB_LIST_ISSUES, GITHUB_GET_AN_ISSUE,
  GITHUB_CREATE_AN_ISSUE, GITHUB_CREATE_ISSUE_COMMENT,
  GITHUB_LIST_PULL_REQUESTS, GITHUB_GET_A_PULL_REQUEST,
  GITHUB_LIST_COMMITS, GITHUB_GET_CONTENTS, GITHUB_SEARCH_CODE,
  GITHUB_SEARCH_ISSUES_AND_PULL_REQUESTS, GITHUB_GET_AUTHENTICATED_USER

Blocked (not in allowed list):
  GITHUB_DELETE_A_REPOSITORY, GITHUB_MERGE_A_PULL_REQUEST
"""

import os
import sys
import json
from dotenv import load_dotenv

load_dotenv()

ALLOWED_ACTIONS = [
    "GITHUB_LIST_REPOSITORIES_FOR_AUTHENTICATED_USER",
    "GITHUB_GET_REPOSITORY",
    "GITHUB_LIST_ISSUES",
    "GITHUB_GET_AN_ISSUE",
    "GITHUB_CREATE_AN_ISSUE",
    "GITHUB_CREATE_ISSUE_COMMENT",
    "GITHUB_LIST_PULL_REQUESTS",
    "GITHUB_GET_A_PULL_REQUEST",
    "GITHUB_LIST_COMMITS",
    "GITHUB_GET_CONTENTS",
    "GITHUB_SEARCH_CODE",
    "GITHUB_SEARCH_ISSUES_AND_PULL_REQUESTS",
    "GITHUB_GET_AUTHENTICATED_USER",
    "GITHUB_LIST_LABELS_FOR_A_REPOSITORY",
    "GITHUB_LIST_REPOSITORY_TOPICS",
    "GITHUB_LIST_BRANCHES",
]


def check_env() -> str:
    api_key = os.getenv("COMPOSIO_API_KEY")
    if not api_key:
        print(
            json.dumps({
                "error": "COMPOSIO_API_KEY not found in environment",
                "fix": "Add COMPOSIO_API_KEY to ~/clawd/skills/github/.env",
                "docs": "https://app.composio.dev → Settings → API Keys",
            }),
            file=sys.stderr,
        )
        sys.exit(1)
    return api_key


def run(user_request: str, user_id: str = "openclaw_user") -> None:
    """Execute a GitHub request via Composio brokered auth."""
    from composio import Composio

    api_key = check_env()
    composio = Composio(api_key=api_key)

    session = composio.create(
        user_id=user_id,
        tools={
            "github": {
                "enable": ALLOWED_ACTIONS,
            }
        },
    )

    github_tools = session.tools()

    result = session.run(
        task=user_request,
        tools=github_tools,
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(
            "Usage: python3 agent.py '<your request>' [--user=<id>]\n"
            "Example: python3 agent.py 'list my repositories'\n"
            "Example: python3 agent.py 'show open issues in octocat/Hello-World'"
        )
        sys.exit(1)

    args = sys.argv[1:]
    uid = "openclaw_user"
    if args[-1].startswith("--user="):
        uid = args[-1].split("=", 1)[1]
        args = args[:-1]

    user_request = " ".join(args)
    run(user_request, user_id=uid)
