
import json
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"

def extract_vscode():

    input_file = RAW_DIR / "developer_events.json"
    output_file = RAW_DIR / "vscode_events.json"

    if not input_file.exists():
        raise FileNotFoundError("developer_events.json not found. Run mock_data_generator.py first.")

    with open(input_file, "r") as file:
        events = json.load(file)

    vscode_events = [
        event for event in events
        if event.get("source") == "vscode"
    ]

    with open(output_file, "w") as file:
        json.dump(vscode_events, file, indent=4)

    print(f"VS Code events extracted: {len(vscode_events)}")

    return vscode_events


if __name__ == "__main__":
    extract_vscode()
