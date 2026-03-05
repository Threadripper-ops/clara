import json
import sys
import os
import re

import datetime

def log(message):
    os.makedirs("logs", exist_ok=True)
    with open("logs/pipeline.log", "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")


def extract_updates(transcript):

    updates = {}

    text = transcript.lower()

    import re

    # transfer timeout detection
    timeout = re.search(r'(\d+)\s*(seconds|second|sec)', text)
    if timeout:
        updates["call_transfer_rules"] = {
            "timeout_seconds": timeout.group(1)
        }

    # emergency routing detection
    if "emergency" in text and "transfer" in text:
        updates["emergency_routing_rules"] = "transfer emergency calls to dispatch"

    if "phone tree" in text:
        updates["emergency_routing_rules"] = "route emergency calls to phone tree"

    # business hours detection
    hours = re.search(r'(\d{1,2}\s?(am|pm)).{0,10}(to|-).{0,10}(\d{1,2}\s?(am|pm))', text)
    if hours:
        updates["business_hours"] = {
            "start": hours.group(1),
            "end": hours.group(4)
        }

    # after-hours rule
    if "after hours" in text:
        updates["after_hours_flow_summary"] = "collect caller information and follow up during business hours"

    return updates


def merge_updates(v1, updates):

    v2 = v1.copy()

    for key, value in updates.items():
        v2[key] = value

    return v2


def main():

    if len(sys.argv) < 3:
        print("Usage: python update_memo.py <memo_v1.json> <onboarding_transcript.txt>")
        return

    memo_path = sys.argv[1]
    onboarding_file = sys.argv[2]

    with open(memo_path) as f:
        memo_v1 = json.load(f)

    with open(onboarding_file) as f:
        transcript = f.read()

    updates = extract_updates(transcript)

    memo_v2 = merge_updates(memo_v1, updates)

    account_id = memo_v1["account_id"]

    output_dir = f"outputs/accounts/{account_id}/v2"

    os.makedirs(output_dir, exist_ok=True)

    output_file = f"{output_dir}/memo.json"

    with open(output_file, "w") as f:
        json.dump(memo_v2, f, indent=2)

    print("Updated memo saved:", output_file)
    print("Detected updates:", updates)
    log(f"Updated memo v2 for {account_id}")


if __name__ == "__main__":
    main()