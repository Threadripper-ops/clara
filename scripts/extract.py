import json
import sys
import os
import datetime

def log(message):
    os.makedirs("logs", exist_ok=True)
    with open("logs/pipeline.log", "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")


def extract_account_data(transcript, account_id):

    memo = {
        "account_id": account_id,
        "company_name": "",
        "business_hours": {
            "days": "",
            "start": "",
            "end": "",
            "timezone": ""
        },
        "office_address": "",
        "services_supported": [],
        "emergency_definition": [],
        "emergency_routing_rules": "",
        "non_emergency_routing_rules": "",
        "call_transfer_rules": "",
        "integration_constraints": "",
        "after_hours_flow_summary": "",
        "office_hours_flow_summary": "",
        "questions_or_unknowns": [],
        "notes": ""
    }

    text = transcript.lower()

    # very light extraction
    if "sprinkler" in text:
        memo["services_supported"].append("sprinkler")

    if "alarm" in text:
        memo["services_supported"].append("fire alarm")

    if "hvac" in text:
        memo["services_supported"].append("hvac")

    if "electrical" in text:
        memo["services_supported"].append("electrical")

    if "leak" in text:
        memo["emergency_definition"].append("sprinkler leak")

    if "alarm triggered" in text:
        memo["emergency_definition"].append("fire alarm triggered")

    # Business hours detection
    import re
    hours = re.search(r'(\d{1,2}\s?(am|pm)).{0,10}(to|-).{0,10}(\d{1,2}\s?(am|pm))', text)

    if hours:
        memo["business_hours"]["start"] = hours.group(1)
        memo["business_hours"]["end"] = hours.group(4)
    else:
        memo["questions_or_unknowns"].append("business_hours")

    if len(memo["services_supported"]) == 0:
        memo["questions_or_unknowns"].append("services_supported")

    if len(memo["emergency_definition"]) == 0:
        memo["questions_or_unknowns"].append("emergency_definition")

    return memo


def main():

    transcript_file = sys.argv[1]
    account_id = sys.argv[2]

    with open(transcript_file, "r") as f:
        transcript = f.read()

    memo = extract_account_data(transcript, account_id)

    output_dir = f"outputs/accounts/{account_id}/v1"
    os.makedirs(output_dir, exist_ok=True)

    with open(f"{output_dir}/memo.json", "w") as f:
        json.dump(memo, f, indent=2)

    print("Generated memo:", f"{output_dir}/memo.json")
    log(f"Generated memo for {account_id}")


if __name__ == "__main__":
    main()