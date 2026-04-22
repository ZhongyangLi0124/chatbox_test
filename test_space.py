
from __future__ import annotations

import os

from gradio_client import Client

SPACE_ID = os.environ.get("SPACE_ID", "osunlp/Quest")
API_NAME = os.environ.get("SPACE_API_NAME", "/run_ui")
QUESTION = os.environ.get(
    "QUESTION",
    "When did the Titanic sink, and how many of the people on board survived?",
)
MAX_TURNS = int(os.environ.get("MAX_TURNS", "16"))
MEMORY_STRATEGY = os.environ.get("MEMORY_STRATEGY", "condenser")
TEMPERATURE = float(os.environ.get("TEMPERATURE", "0.4"))


def main() -> int:
    token = os.environ.get("HF_TOKEN", "").strip() or None
    print(f"[1/3] connecting to {SPACE_ID} "
          f"({'with HF_TOKEN' if token else 'anonymous'}) ...")
    client = Client(SPACE_ID, hf_token=token) if token else Client(SPACE_ID)

    print(f"[2/3] Space API signature:\n{'-' * 60}")
    try:
        client.view_api()
    except Exception as exc:
        print(f"(view_api failed: {exc})")
    print("-" * 60)

    print(f"[3/3] submitting question via {API_NAME}")
    print(f"       question = {QUESTION!r}")
    print(f"       max_turns={MAX_TURNS} memory={MEMORY_STRATEGY} "
          f"temperature={TEMPERATURE}")
    print("-" * 60)

    job = client.submit(
        QUESTION,
        MAX_TURNS,
        MEMORY_STRATEGY,
        TEMPERATURE,
        api_name=API_NAME,
    )

    last_answer = ""
    for update in job:
        answer, _trace = update
        if answer and answer != last_answer:
            last_answer = answer
            snippet = answer if len(answer) < 300 else answer[:300] + "..."
            print(f"[stream] {snippet}\n")

    print("=" * 60)
    print("FINAL ANSWER:")
    print(last_answer or "(empty)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
