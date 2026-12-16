
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUTPUT = Path("backend/data/raw")
OUTPUT.mkdir(parents=True, exist_ok=True)

developers = ["DEV001", "DEV002", "DEV003"]
teams = ["Team A", "Team B"]

events = []

sources = {
    "github": ["commit", "pull_request"],
    "slack": ["notification", "message"],
    "jira": ["task_update", "issue_created"],
    "vscode": ["coding", "file_save", "idle"]
}

start = datetime.now(timezone.utc) - timedelta(days=1)

for i in range(500):
    source = random.choice(list(sources.keys()))

    event = {
        "event_id": f"EVT{i+1:04d}",
        "developer_id": random.choice(developers),
        "team": random.choice(teams),
        "source": source,
        "event_type": random.choice(sources[source]),
        "timestamp": (
            start + timedelta(minutes=random.randint(0, 1440))
        ).isoformat()
    }

    events.append(event)

with open(OUTPUT / "developer_events.json", "w") as f:
    json.dump(events, f, indent=4)

print(f"Generated {len(events)} developer events.")
