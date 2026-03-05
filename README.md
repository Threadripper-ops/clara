# Clara AI Automation Pipeline

This project implements an **automation system that converts customer call conversations into deployable AI voice agent configurations**.

The system processes two stages of client interaction:

* **Demo calls → generate preliminary AI agents (v1)**
* **Onboarding calls → refine and update the agent configuration (v2)**

The pipeline is orchestrated using **n8n workflows** and **Python scripts**, with optional **Whisper-based transcription** for audio recordings.

---

# System Architecture

```
Demo Call Recording
        ↓
   Whisper Transcription
        ↓
dataset/demo_calls/*.txt
        ↓
       n8n Workflow
        ↓
     extract.py
        ↓
   memo.json (v1)
        ↓
 generate_agent.py
        ↓
 agent_spec.json (v1)

Onboarding Recording
        ↓
Whisper Transcription
        ↓
dataset/onboarding_calls/*.txt
        ↓
    update_memo.py
        ↓
     memo.json (v2)
        ↓
 generate_agent.py
        ↓
 agent_spec.json (v2)
        ↓
        diff.py
        ↓
   changelog.md
```

---

# Project Structure

```
clara/

README.md

recordings/
  demo_calls/
  onboarding_calls/

dataset/
  demo_calls/
  onboarding_calls/

scripts/
  extract.py
  generate_agent.py
  update_memo.py
  diff.py
  transcribe.py

outputs/
  accounts/

changelog/

logs/
  pipeline.log

workflows/
  Demo Pipeline - Generate Agent v1.json
  Onboarding Pipeline - Generate Agent v2.json
```

---

# Setup Instructions

## 1. Clone the Repository

```
git clone <repository-url>
cd clara
```

---

## 2. Create a Python Virtual Environment

```
python -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Dependencies

```
pip install openai-whisper
pip install torch
```

---

## 4. Start n8n

```
n8n start
```

Open the UI in your browser:

```
http://localhost:5678
```

---

## 5. Import Workflows

Import the following workflow files in n8n:

```
workflows/Demo Pipeline - Generate Agent v1.json
workflows/Onboarding Pipeline - Generate Agent v2.json
```

---

# Audio Transcription (Optional)

If audio recordings are provided instead of transcripts, you can generate transcripts locally using **OpenAI Whisper**.

### Demo Call Transcription

```
python scripts/transcribe.py recordings/demo_calls/demo1.m4a
```

Output:

```
dataset/demo_calls/demo1.txt
```

---

### Onboarding Call Transcription

```
python scripts/transcribe.py recordings/onboarding_calls/onboard1.m4a
```

Output:

```
dataset/onboarding_calls/onboard1.txt
```

These transcripts are used as inputs to the automation pipelines.

---

# Running the Pipelines

## Demo Pipeline (Generate Agent v1)

Input transcripts:

```
dataset/demo_calls/*.txt
```

Run the **Demo Pipeline** workflow in n8n.

Output:

```
outputs/accounts/<account_id>/v1/memo.json
outputs/accounts/<account_id>/v1/agent_spec.json
```

---

## Onboarding Pipeline (Generate Agent v2)

Input transcripts:

```
dataset/onboarding_calls/*.txt
```

Run the **Onboarding Pipeline** workflow.

Output:

```
outputs/accounts/<account_id>/v2/memo.json
outputs/accounts/<account_id>/v2/agent_spec.json
```

---

# Versioning and Change Tracking

When onboarding updates are processed, the system compares the **v1 configuration with v2** and generates a changelog.

Example file:

```
changelog/account_1_changes.md
```

Example output:

```
# Configuration Changes

## Business Hours
- Updated business_hours.start: 8am → 9am

## Routing Rules
- Added emergency_routing_rules: route emergency calls to dispatch

## Transfer Rules
- Updated timeout_seconds: 30 → 60
```

---

# Logging

Pipeline activity is recorded in:

```
logs/pipeline.log
```

Example:

```
2026-03-05 12:10 Generated memo for account_1
2026-03-05 12:10 Generated agent spec v1
2026-03-05 12:12 Updated memo v2
2026-03-05 12:12 Generated agent spec v2
2026-03-05 12:12 Generated changelog
```

Logging helps track execution and debug pipeline runs.

---

# Example Output

```
outputs/accounts/account_1/

v1/
  memo.json
  agent_spec.json

v2/
  memo.json
  agent_spec.json

changelog/
  account_1_changes.md
```

---

# Key Design Principles

The system was designed with the following goals:

* **Automation-first architecture**
* **Clear separation of demo assumptions vs onboarding updates**
* **Versioned agent configuration**
* **Structured data extraction**
* **Reproducible workflows**

---

# Known Limitations

* Extraction logic is rule-based and may miss complex phrasing.
* Business hours detection relies on simple regex patterns.
* Retell integration is simulated through agent configuration JSON.


---

# Demo Video

A short demo video (3–5 minutes) accompanies this repository and demonstrates:

* Running the demo pipeline
* Generating v1 agent configurations
* Processing onboarding updates
* Generating v2 agent configurations and changelogs

```
https://www.loom.com/share/1091bea4eb724712bf94dbddedbae995
```

---
