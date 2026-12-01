"""Pocket Punchwalk — Muse Ember extraction + verified punch list.

One Ember call per walkthrough. Reasoning is pinned to minimal and the output
is terse JSON, because Ember's default reasoning would burn the budget.
Pricing (prompts <=200K tokens): $0.10 / 1M input, $0.50 / 1M output.
"""
import json
import os
import urllib.request

from verify import verify_items, group_by_trade

MODEL = "muse-ember-1.0"
BASE = os.environ.get("META_API_BASE", "https://api.meta.ai/v1")
INPUT_PER_1M = 0.10
OUTPUT_PER_1M = 0.50

SYSTEM_PROMPT = (
    "You extract punch-list items from a property walkthrough transcript. "
    "Reply with ONLY a JSON array. Each element: "
    '{"room": "...", "task": "...", "trade": "electrical|plumbing|hvac|paint|carpentry|drywall|flooring|appliance|cleaning|landscaping|general", '
    '"severity": "low|medium|high", "quote": "..."} '
    "The quote MUST be copied word-for-word from the transcript — it will be "
    "checked character-by-character and the item discarded if it does not match. "
    "One item per distinct defect or job. No commentary, no markdown fences."
)


def estimate_cost(usage: dict) -> float:
    return (usage.get("prompt_tokens", 0) * INPUT_PER_1M
            + usage.get("completion_tokens", 0) * OUTPUT_PER_1M) / 1_000_000


def call_ember(transcript: str, api_key: str) -> tuple[list, dict]:
    body = json.dumps({
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": transcript},
        ],
        "max_tokens": 1200,
        "temperature": 0,
        # Ember defaults to max reasoning; minimal keeps a walk under a cent.
        "reasoning_effort": "minimal",
    }).encode()
    req = urllib.request.Request(
        f"{BASE}/chat/completions", data=body, method="POST",
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {api_key}"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read())
    text = data["choices"][0]["message"]["content"].strip()
    if text.startswith("```"):
        text = text.strip("`")
        text = text[text.find("["):]
    items = json.loads(text[text.find("["):text.rfind("]") + 1])
    return items, data.get("usage", {})


def process(transcript: str, api_key: str) -> dict:
    """Full pipeline: Ember proposes, code verifies, drops are shown."""
    proposed, usage = call_ember(transcript, api_key)
    result = verify_items(transcript, proposed)
    return {
        "model": MODEL,
        "proposed": len(proposed),
        "verified": result["verified"],
        "by_trade": group_by_trade(result["verified"]),
        "dropped": result["dropped"],
        "usage": usage,
        "estimated_cost_usd": round(estimate_cost(usage), 6),
    }
