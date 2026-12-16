
import json
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"

def extract_jira():

    input_file = RAW_DIR / "developer_events.json"
    output_file = RAW_DIR / "jira_events.json"

    if not input_file.exists():
        raise FileNotFoundError("developer_events.json not found. Run mock_data_generator.py first.")

    with open(input_file, "r") as file:
        events = json.load(file)

    jira_events = [
        event for event in events
        if event.get("source") == "jira"
    ]

    with open(output_file, "w") as file:
        json.dump(jira_events, file, indent=4)

    print(f"Jira events extracted: {len(jira_events)}")

    return jira_events


if __name__ == "__main__":
    extract_jira()
