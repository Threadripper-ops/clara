import json
import sys
import os
import datetime

def log(message):
    os.makedirs("logs", exist_ok=True)
    with open("logs/pipeline.log", "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")


def build_agent_prompt(memo):

    company = memo.get("company_name")

    if not company:
        company = "Service Company"

    services = memo.get("services_supported", [])
    emergency = memo.get("emergency_definition", [])

    services_text = ", ".join(services) if services else "general services"
    emergency_text = ", ".join(emergency) if emergency else "situations requiring urgent assistance"

    prompt = f"""
You are the AI phone agent for {company}.

The company provides the following services:
{services_text}

Emergency situations include:
{emergency_text}

BUSINESS HOURS FLOW
1. Greet the caller professionally.
2. Ask the reason for the call.
3. Collect the caller's name and phone number.
4. Determine whether the request is emergency or non-emergency.
5. Transfer the call if required.
6. If transfer fails, apologize and take a message.
7. Ask if the caller needs anything else.
8. Close the call politely.

AFTER HOURS FLOW
1. Greet the caller and explain the office is closed.
2. Ask the purpose of the call.
3. Determine if the situation is an emergency.
4. If emergency, collect name, phone number, and address immediately.
5. Attempt to transfer to the emergency contact.
6. If transfer fails, apologize and assure quick follow-up.
7. If non-emergency, collect details for follow-up during business hours.
8. Ask if anything else is needed.
9. Close the call politely.
"""

    return prompt.strip()


def generate_agent_spec(memo, version):

    company = memo.get("company_name")

    if not company:
        company = "Service Company"

    prompt = build_agent_prompt(memo)

    agent_spec = {
        "agent_name": company + " AI Agent",
        "voice_style": "professional",
        "system_prompt": prompt,
        "key_variables": {
            "business_hours": memo.get("business_hours", {}),
            "services_supported": memo.get("services_supported", []),
            "emergency_definition": memo.get("emergency_definition", [])
        },
        "call_transfer_protocol": "Transfer the call to dispatch or emergency contact when required.",
        "fallback_protocol": "If transfer fails, apologize and collect a message for follow-up.",
        "version": version
    }

    return agent_spec


def main():

    if len(sys.argv) < 2:
        print("Usage: python generate_agent.py <memo.json>")
        return

    memo_path = sys.argv[1]

    with open(memo_path, "r") as f:
        memo = json.load(f)

    account_id = memo["account_id"]

    version = "v2" if "v2" in memo_path else "v1"

    agent_spec = generate_agent_spec(memo, version)

    output_dir = f"outputs/accounts/{account_id}/{version}"

    os.makedirs(output_dir, exist_ok=True)

    output_file = f"{output_dir}/agent_spec.json"

    with open(output_file, "w") as f:
        json.dump(agent_spec, f, indent=2)

    print("Agent spec generated at:", output_file)
    log(f"Generated agent spec {version} for {account_id}")


if __name__ == "__main__":
    main()