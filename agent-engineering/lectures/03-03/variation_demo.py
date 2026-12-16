"""
Lecture 3.3 — Variation Demo
Agent Engineering

Sends each of three prompts five times and counts the different replies.
The Claude API no longer lets you set temperature, top_p, or top_k, so every
request samples at the default settings (temperature 1.0). The demo shows
where that sampling changes the reply and where it does not.

Setup (README.md has the full steps):
    python3 -m venv venv
    source venv/bin/activate        # Windows PowerShell: venv/Scripts/Activate.ps1
    pip install -r requirements.txt
    python variation_demo.py

API key: this script reads ANTHROPIC_API_KEY from your shell environment.
Set it in the terminal before you run the script:
    macOS / Linux:        export ANTHROPIC_API_KEY=sk-ant-your-key-here
    Windows PowerShell:   $env:ANTHROPIC_API_KEY="sk-ant-your-key-here"
"""

import anthropic

client = anthropic.Anthropic()

# From one clear answer to many good answers.
PROMPTS = [
    "Name a color.",
    "In one sentence, explain what a variable is in programming.",
    "Write a one-sentence slogan for a coffee shop.",
]
RUNS_PER_PROMPT = 5

for prompt in PROMPTS:
    print(f'\n--- "{prompt}" ---')
    replies = []

    for i in range(RUNS_PER_PROMPT):
        # No temperature argument: the API no longer accepts one.
        response = client.messages.create(
            model="claude-haiku-5-5",  # Haiku — fast and cheap for demos
            max_tokens=100,
            messages=[{"role": "user", "content": prompt}]
        )
        # Haiku 5.5 can start a reply with a thinking block, so select text blocks by type.
        text = "".join(b.text for b in response.content if b.type == "text").strip()
        replies.append(text)
        print(f"  Run {i+1}: {text}")

    unique = len(set(replies))
    print(f"  → {unique} different replies out of {RUNS_PER_PROMPT}")

print("\n" + "=" * 50)
print("\nKey takeaway:")
print("  One clear answer   → the same reply nearly every time")
print("  One clear meaning  → the wording changes, the meaning does not")
print("  Many good answers  → a different answer nearly every time")
print("  You cannot turn sampling off. A clear prompt and clear context")
print("  are what make an agent's choices consistent.")
