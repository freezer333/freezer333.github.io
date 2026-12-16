"""
Lecture 3.3 — Well-Configured Agent API Call
Agent Engineering

Shows the recommended settings for an agent API call: a capable model,
a reasonable max_tokens, and a clear system prompt. The Claude API no
longer accepts temperature, top_p, or top_k, so the call leaves them out.

Setup (README.md has the full steps):
    python3 -m venv venv
    source venv/bin/activate        # Windows PowerShell: venv/Scripts/Activate.ps1
    pip install -r requirements.txt
    python generation_config.py

API key: this script reads ANTHROPIC_API_KEY from your shell environment.
Set it in the terminal before you run the script:
    macOS / Linux:        export ANTHROPIC_API_KEY=sk-ant-your-key-here
    Windows PowerShell:   $env:ANTHROPIC_API_KEY="sk-ant-your-key-here"
"""

import anthropic

client = anthropic.Anthropic()

# --- Agent-optimized configuration ---
AGENT_CONFIG = {
    "model": "claude-sonnet-4-6",
    "max_tokens": 4096,
    # No temperature: the API no longer accepts it. The system prompt
    # and context are what keep the agent consistent.
}

SYSTEM_PROMPT = """You are a code analysis assistant. When asked about code,
explain clearly and concisely. If you identify a bug, state the line,
the problem, and the fix."""

# --- Example: analyze some code ---
code_to_analyze = '''
def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)
'''

response = client.messages.create(
    **AGENT_CONFIG,
    system=SYSTEM_PROMPT,
    messages=[{
        "role": "user",
        "content": f"What happens if I call this function with an empty list?\n\n```python{code_to_analyze}```"
    }]
)

print("=== Agent Response ===")
print(response.content[0].text)

print("\n=== Configuration Used ===")
print(f"Model:       {AGENT_CONFIG['model']}")
print(f"Max tokens:  {AGENT_CONFIG['max_tokens']}")
print(f"Stop reason: {response.stop_reason}")
print(f"Tokens:      {response.usage.input_tokens} in, {response.usage.output_tokens} out")

print("\n=== Why These Settings ===")
print("  system prompt   → A clear role and output format keep replies consistent")
print("  max_tokens=4096 → Enough room for detailed responses")
print("  Sonnet          → Balanced: good reasoning, reasonable cost")
