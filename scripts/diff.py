import json
import sys
import os
import datetime

def log(message):
    os.makedirs("logs", exist_ok=True)
    with open("logs/pipeline.log", "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")


def compare_dicts(v1, v2, path=""):
    changes = []

    for key in v2:

        new_path = f"{path}.{key}" if path else key

        if key not in v1:
            changes.append(f"Added {new_path}: {v2[key]}")

        else:

            if isinstance(v2[key], dict) and isinstance(v1[key], dict):
                changes.extend(compare_dicts(v1[key], v2[key], new_path))

            elif v2[key] != v1[key]:
                changes.append(f"Updated {new_path}: {v1[key]} → {v2[key]}")

    return changes


def main():

    if len(sys.argv) < 3:
        print("Usage: python diff.py <memo_v1.json> <memo_v2.json>")
        return

    v1_path = sys.argv[1]
    v2_path = sys.argv[2]

    with open(v1_path) as f:
        v1 = json.load(f)

    with open(v2_path) as f:
        v2 = json.load(f)

    changes = compare_dicts(v1, v2)

    account_id = v1["account_id"]

    os.makedirs("changelog", exist_ok=True)

    output_file = f"changelog/{account_id}_changes.md"

    with open(output_file, "w") as f:

        f.write("# Configuration Changes\n\n")

        if not changes:
            f.write("No changes detected.\n")
        else:

            sections = {
                "Business Hours": [],
                "Routing Rules": [],
                "Transfer Rules": [],
                "Other Changes": []
            }

            for change in changes:
                if "business_hours" in change:
                    sections["Business Hours"].append(change)

                elif "routing" in change:
                    sections["Routing Rules"].append(change)

                elif "transfer" in change or "timeout" in change:
                    sections["Transfer Rules"].append(change)

                else:
                    sections["Other Changes"].append(change)

            for section, items in sections.items():
                if items:
                    f.write(f"\n## {section}\n")
                    for item in items:
                        f.write(f"- {item}\n")

    print("Changelog generated:", output_file)
    log(f"Generated changelog for {account_id}")


if __name__ == "__main__":
    main()