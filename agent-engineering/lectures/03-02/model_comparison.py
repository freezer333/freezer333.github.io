"""
Lecture 3.2 — Model Comparison
Agent Engineering

Same prompt sent to different model tiers. Compare speed, output,
and token usage across Haiku, Sonnet, and Opus.

Setup (README.md has the full steps):
    python3 -m venv venv
    source venv/bin/activate        # Windows PowerShell: venv/Scripts/Activate.ps1
    pip install -r requirements.txt
    python model_comparison.py

API key: this script reads ANTHROPIC_API_KEY from your shell environment.
Set it in the terminal before you run the script:
    macOS / Linux:        export ANTHROPIC_API_KEY=sk-ant-your-key-here
    Windows PowerShell:   $env:ANTHROPIC_API_KEY="sk-ant-your-key-here"
"""

import time
import anthropic

client = anthropic.Anthropic()

PROMPT = "Explain what a REST API is in 2-3 sentences."
MODELS = [
    ("claude-haiku-5-5", "Haiku (fast/cheap)"),
    ("claude-sonnet-4-6", "Sonnet (balanced)"),
    ("claude-opus-4-6", "Opus (frontier)"),
]

print(f'Prompt: "{PROMPT}"\n')
print("=" * 60)

for model_id, label in MODELS:
    start = time.time()

    response = client.messages.create(
        model=model_id,
        max_tokens=256,
        messages=[{"role": "user", "content": PROMPT}]
    )

    elapsed = time.time() - start

    print(f"\n--- {label} ({model_id}) ---")
    # Some models start a reply with a thinking block, so select text blocks by type.
    text = "".join(b.text for b in response.content if b.type == "text")
    print(f"Response: {text}")
    print(f"Time:     {elapsed:.2f}s")
    print(f"Tokens:   {response.usage.input_tokens} in, {response.usage.output_tokens} out")

print("\n" + "=" * 60)
print("\nNotice:")
print("  - Haiku is fastest and cheapest — good for simple tasks and high volume")
print("  - Sonnet balances quality and speed — the default for most agent work")
print("  - Opus is the most capable but slowest and most expensive")
print("  - All three handle this simple task well — for harder tasks, the gap widens")
print("  - The model parameter is just a string — switching is trivial")
