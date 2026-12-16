
import json
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"

def extract_slack():

    input_file = RAW_DIR / "developer_events.json"
    output_file = RAW_DIR / "slack_events.json"

    if not input_file.exists():
        raise FileNotFoundError("developer_events.json not found. Run mock_data_generator.py first.")

    with open(input_file, "r") as file:
        events = json.load(file)

    slack_events = [
        event for event in events
        if event.get("source") == "slack"
    ]

    with open(output_file, "w") as file:
        json.dump(slack_events, file, indent=4)

    print(f"Slack events extracted: {len(slack_events)}")

    return slack_events


if __name__ == "__main__":
    extract_slack()
