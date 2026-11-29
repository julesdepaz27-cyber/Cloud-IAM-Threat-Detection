import json
from pathlib import Path

events_folder = Path(__file__).parent / "simulated-events"

iam_changes = {
    "PutUserPolicy",
    "PutRolePolicy",
    "AttachUserPolicy",
    "AttachRolePolicy",
    "CreatePolicyVersion",
    "SetDefaultPolicyVersion"
}

print("=== AWS Cloud Security Threat Detection ===\n")

for file in sorted(events_folder.glob("*.json")):
    with file.open(encoding="utf-8") as f:
        event = json.load(f)

    event_name = event.get("eventName", "")
    event_source = event.get("eventSource", "")
    error_code = event.get("errorCode", "") or ""
    response = event.get("responseElements") or {}

    if error_code.startswith("AccessDenied") or error_code.endswith("UnauthorizedOperation"):
        result = "ALERT: Unauthorized API activity"

    elif event_name == "ConsoleLogin" and response.get("ConsoleLogin") == "Failure":
        result = "ALERT: Failed console login"

    elif event_source == "iam.amazonaws.com" and event_name in iam_changes:
        result = "ALERT: IAM policy change"

    else:
        result = "NORMAL: No threat detected"

    print(f"File: {file.name}")
    print(f"Event: {event_name}")
    print(f"Result: {result}\n")

print("=== Security Analysis Complete ===")
