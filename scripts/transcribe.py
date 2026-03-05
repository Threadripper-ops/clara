import whisper
import sys
import os
from pathlib import Path


def transcribe(audio_path):
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)
    return result["text"]


def get_output_dir(audio_path: str) -> str:

    p = Path(audio_path).resolve()
    parts = [part.lower() for part in p.parts]

    if "demo_calls" in parts:
        return "dataset/demo_calls"
    elif "onboarding_calls" in parts:
        return "dataset/onboarding_calls"
    else:
        raise ValueError(
            "Audio path must contain 'recordings/demo_calls' or 'recordings/onboarding_calls'"
        )


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/transcribe.py <audio_file>")
        sys.exit(1)

    audio_path = sys.argv[1]

    if not os.path.exists(audio_path):
        print(f"Error: audio file not found: {audio_path}")
        sys.exit(1)

    transcript = transcribe(audio_path)

    filename = os.path.splitext(os.path.basename(audio_path))[0]

    output_dir = get_output_dir(audio_path)
    os.makedirs(output_dir, exist_ok=True)

    output_file = os.path.join(output_dir, f"{filename}.txt")

    with open(output_file, "w") as f:
        f.write(transcript)

    print("Transcript saved:", output_file)


if __name__ == "__main__":
    main()