import csv
import os
import sys

sys.path.append("..")
from LLMcalls import chat_ollama

LABELS = ["bug", "question", "feature_request"]

if __name__ == "__main__":
    rows = []
    for filename in sorted(os.listdir("reports")):
        if not filename.endswith(".txt"):
            continue
        content = open(os.path.join("reports", filename), encoding="utf-8").read()
        prompt = (
            "Classify this report as exactly one of: bug, question, feature_request. "
            f"Reply with only the label.\n\nReport:\n{content}"
        )
        answer = chat_ollama("qwen2.5-coder:7b", prompt, timeout_seconds=120)[
            "message"
        ]["content"]
        label = next((l for l in LABELS if l in answer.lower()), "unknown")
        print(filename, label)
        rows.append([filename, label])

    with open("reports/summary.csv", "w", newline="") as f:
        csv.writer(f).writerows([["filename", "label"]] + rows)
