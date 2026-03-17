---
name: google-calendar
description: Google Calendar skill using Composio brokered OAuth — read events, check availability, create and update calendar events. Requires COMPOSIO_API_KEY in .env and Google Calendar connected at app.composio.dev. Use when user asks about schedule, meetings, availability, or wants to create/update calendar events. Always confirm event details before creating.
metadata:
  openclaw:
    requires:
      bins: ["python3"]
      env: ["COMPOSIO_API_KEY"]
---

# Google Calendar Skill (Composio-backed)

Read and write Google Calendar access through Composio's managed authentication. OAuth tokens stored in Composio vault — never on your local filesystem.

## When to Use This Skill

Activate this skill when the user says:

- "What's on my calendar today / this week?"
- "Am I free on Thursday at 2pm?"
- "Schedule a meeting with alice@example.com for Friday at 3pm"
- "Create a calendar event: Team standup, daily 9am"
- "Show my upcoming events"
- "What meetings do I have tomorrow?"
- "Cancel my 4pm meeting on Tuesday" (moves to trash — not permanent delete)
- "Update the 2pm meeting to include bob@example.com"

Do NOT activate for:
- "Delete all my calendar data" → blocked at API level
- "Share my calendar with everyone" → use Google Calendar settings directly

## Prerequisites

1. Composio account at app.composio.dev
2. Google Calendar connected: `python3 ~/clawd/skills/composio-auth/agent.py connect googlecalendar`
3. `COMPOSIO_API_KEY` in `~/clawd/skills/google-calendar/.env`
4. Python packages: `pip install -r requirements.txt`

## Exact Commands

```bash
cd ~/clawd/skills/google-calendar && python3 agent.py "what's on my calendar today"
python3 agent.py "am I free tomorrow at 2pm"
python3 agent.py "create event: Team Sync on Friday March 7 at 10am for 1 hour"
python3 agent.py "list my events this week"
python3 agent.py "update event 'Budget Review' to add sarah@example.com as attendee"
```

## Allowed Actions

| User Request | Composio Action |
|---|---|
| List events | GOOGLECALENDAR_LIST_EVENTS |
| Get event | GOOGLECALENDAR_GET_EVENT |
| Create event | GOOGLECALENDAR_CREATE_EVENT |
| Update event | GOOGLECALENDAR_UPDATE_EVENT |
| Delete event | GOOGLECALENDAR_DELETE_EVENT |
| List calendars | GOOGLECALENDAR_LIST_CALENDARS |
| Get calendar | GOOGLECALENDAR_GET_CALENDAR |
| Check free/busy | GOOGLECALENDAR_GET_FREEBUSY |
| Find a time | GOOGLECALENDAR_FIND_TIME_SLOTS |

## Output Format

### List events
```
📅 Your events this week:
1. Team Standup     | Mon Mar 3 | 9:00–9:30am  | Google Meet link
2. Budget Review    | Wed Mar 5 | 2:00–3:00pm  | attendees: alice, bob
3. 1:1 with Sarah   | Thu Mar 6 | 4:00–4:30pm  |
```

### Create event (always confirm first)
```
📌 Event created:
Title:    Team Sync
Date:     Friday, March 7, 2025
Time:     10:00–11:00am
Calendar: alice@example.com (primary)
Link:     https://calendar.google.com/...
```

## Error Handling

| Error | Cause | Fix |
|---|---|---|
| `COMPOSIO_API_KEY not found` | Missing .env key | Add key to .env |
| `Calendar not connected` | OAuth incomplete | Run composio-auth connect googlecalendar |
| `Token expired` | OAuth refresh failed | Re-run connect flow |
| `Event not found` | Wrong event ID | List events first to find ID |
