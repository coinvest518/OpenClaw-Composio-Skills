"""
Composio Auth Manager — manage OAuth connections for AI agents.

Commands:
  connect <service> [--user=<id>]     Initiate OAuth flow for a service
  status  <service> [--user=<id>]     Check connection status
  list    [--user=<id>]               List all connected accounts
  disconnect <service> [--user=<id>]  Remove a connected account
  services                            List available services from Composio

Examples:
  python3 agent.py connect gmail
  python3 agent.py status github --user=alice
  python3 agent.py list
  python3 agent.py disconnect slack
"""

import os
import sys
import json
from dotenv import load_dotenv

load_dotenv()

# ─── Helpers ────────────────────────────────────────────────────────────────

def check_env() -> str:
    """Validate COMPOSIO_API_KEY is present; exit with a clear message if not."""
    api_key = os.getenv("COMPOSIO_API_KEY")
    if not api_key:
        _error_exit(
            "COMPOSIO_API_KEY not found in environment",
            fix="Add COMPOSIO_API_KEY=comp_xxx to ~/clawd/skills/composio-auth/.env",
            docs="https://app.composio.dev → Settings → API Keys",
        )
    return api_key


def _error_exit(message: str, **extra) -> None:
    payload = {"error": message}
    payload.update(extra)
    print(json.dumps(payload, indent=2), file=sys.stderr)
    sys.exit(1)


def _parse_args(argv: list[str]) -> tuple[str, str, str]:
    """Return (command, service, user_id) from sys.argv[1:]."""
    user_id = "openclaw_user"
    filtered = []
    for arg in argv:
        if arg.startswith("--user="):
            user_id = arg.split("=", 1)[1]
        else:
            filtered.append(arg)

    command = filtered[0].lower() if filtered else ""
    service = filtered[1].lower() if len(filtered) > 1 else ""
    return command, service, user_id


# ─── Actions ────────────────────────────────────────────────────────────────

def cmd_connect(composio, service: str, user_id: str) -> None:
    """Initiate an OAuth connection for the given service."""
    if not service:
        _error_exit("Service name required", usage="python3 agent.py connect <service>")

    try:
        connection_request = composio.connected_accounts.initiate(
            user_id=user_id,
            app_name=service.upper(),
        )
        result = {
            "status": "pending",
            "service": service,
            "user_id": user_id,
            "auth_url": getattr(connection_request, "redirect_url", None)
                        or getattr(connection_request, "auth_url", None)
                        or str(connection_request),
            "next_step": (
                f"Open the auth_url in your browser to complete the OAuth flow, "
                f"then run: python3 agent.py status {service} --user={user_id}"
            ),
        }
    except Exception as exc:
        _error_exit(f"Failed to initiate connection for {service}", detail=str(exc))

    print(json.dumps(result, indent=2))


def cmd_status(composio, service: str, user_id: str) -> None:
    """Check the connection status for a service."""
    if not service:
        _error_exit("Service name required", usage="python3 agent.py status <service>")

    try:
        accounts = composio.connected_accounts.list(user_id=user_id)
        matched = [
            a for a in accounts
            if getattr(a, "app_name", "").lower() == service.lower()
               or getattr(a, "service", "").lower() == service.lower()
        ]
        if not matched:
            result = {
                "status": "not_connected",
                "service": service,
                "user_id": user_id,
                "fix": f"Run: python3 agent.py connect {service} --user={user_id}",
            }
        else:
            acct = matched[0]
            result = {
                "status": getattr(acct, "status", "active"),
                "service": service,
                "user_id": user_id,
                "connection_id": getattr(acct, "id", None),
                "account_label": getattr(acct, "display_name", None)
                                 or getattr(acct, "email", None),
            }
    except Exception as exc:
        _error_exit(f"Failed to get status for {service}", detail=str(exc))

    print(json.dumps(result, indent=2))


def cmd_list(composio, user_id: str) -> None:
    """List all connected accounts for a user."""
    try:
        accounts = composio.connected_accounts.list(user_id=user_id)
        items = []
        for acct in accounts:
            items.append({
                "service": getattr(acct, "app_name", None)
                           or getattr(acct, "service", "unknown"),
                "status": getattr(acct, "status", "active"),
                "connection_id": getattr(acct, "id", None),
                "account_label": getattr(acct, "display_name", None)
                                 or getattr(acct, "email", None),
            })
        result = {"user_id": user_id, "connected_accounts": items, "count": len(items)}
    except Exception as exc:
        _error_exit("Failed to list connected accounts", detail=str(exc))

    print(json.dumps(result, indent=2))


def cmd_disconnect(composio, service: str, user_id: str) -> None:
    """Remove a connected account for a service."""
    if not service:
        _error_exit("Service name required", usage="python3 agent.py disconnect <service>")

    try:
        accounts = composio.connected_accounts.list(user_id=user_id)
        matched = [
            a for a in accounts
            if getattr(a, "app_name", "").lower() == service.lower()
               or getattr(a, "service", "").lower() == service.lower()
        ]
        if not matched:
            _error_exit(
                f"No active connection found for {service}",
                user_id=user_id,
                fix=f"Run 'python3 agent.py list --user={user_id}' to see connected accounts.",
            )
        connection_id = getattr(matched[0], "id", None)
        composio.connected_accounts.delete(connection_id=connection_id)
        result = {
            "status": "disconnected",
            "service": service,
            "user_id": user_id,
            "connection_id": connection_id,
        }
    except SystemExit:
        raise
    except Exception as exc:
        _error_exit(f"Failed to disconnect {service}", detail=str(exc))

    print(json.dumps(result, indent=2))


def cmd_services(composio) -> None:
    """List available app/service names from Composio."""
    try:
        apps = composio.apps.list()
        items = [
            {"name": getattr(a, "name", None), "key": getattr(a, "key", None)}
            for a in apps
        ]
        result = {"available_services": items, "count": len(items)}
    except Exception as exc:
        _error_exit("Failed to list services", detail=str(exc))

    print(json.dumps(result, indent=2))


# ─── Entry point ────────────────────────────────────────────────────────────

USAGE = (
    "Usage:\n"
    "  python3 agent.py connect <service> [--user=<id>]\n"
    "  python3 agent.py status  <service> [--user=<id>]\n"
    "  python3 agent.py list              [--user=<id>]\n"
    "  python3 agent.py disconnect <service> [--user=<id>]\n"
    "  python3 agent.py services\n"
)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(USAGE)
        sys.exit(1)

    api_key = check_env()

    from composio import Composio

    composio = Composio(api_key=api_key)

    command, service, user_id = _parse_args(sys.argv[1:])

    dispatch = {
        "connect": lambda: cmd_connect(composio, service, user_id),
        "status": lambda: cmd_status(composio, service, user_id),
        "list": lambda: cmd_list(composio, user_id),
        "disconnect": lambda: cmd_disconnect(composio, service, user_id),
        "services": lambda: cmd_services(composio),
    }

    if command not in dispatch:
        print(f"Unknown command: {command!r}\n\n{USAGE}", file=sys.stderr)
        sys.exit(1)

    dispatch[command]()
