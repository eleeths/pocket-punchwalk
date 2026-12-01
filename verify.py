"""Pocket Punchwalk — deterministic verification layer (no model involved).

The model proposes; this code disposes. Every punch-list item must carry a
verbatim quote from the transcript. An item is kept only if its quote is an
exact substring of the transcript (after whitespace normalization applied
identically to both sides). Failures are dropped AND reported — never hidden.
"""
import re

TRADES = [
    "electrical", "plumbing", "hvac", "paint", "carpentry", "drywall",
    "flooring", "appliance", "cleaning", "landscaping", "general",
]
SEVERITIES = ["low", "medium", "high"]


def normalize(text: str) -> str:
    """Collapse all whitespace runs to single spaces and strip."""
    return re.sub(r"\s+", " ", text or "").strip()


def verify_items(transcript: str, items: list) -> dict:
    """Split model-proposed items into verified and dropped.

    Returns {"verified": [...], "dropped": [{item, reason}, ...]}.
    A dropped item is evidence the checker works — it is shown to the user.
    """
    norm_transcript = normalize(transcript)
    verified, dropped = [], []
    for item in items or []:
        if not isinstance(item, dict):
            dropped.append({"item": item, "reason": "not an object"})
            continue
        quote = normalize(item.get("quote", ""))
        if not quote:
            dropped.append({"item": item, "reason": "missing quote"})
            continue
        if quote not in norm_transcript:
            dropped.append({"item": item, "reason": "quote not found verbatim in transcript"})
            continue
        trade = str(item.get("trade", "general")).lower().strip()
        if trade not in TRADES:
            trade = "general"
        severity = str(item.get("severity", "medium")).lower().strip()
        if severity not in SEVERITIES:
            severity = "medium"
        verified.append({
            "room": str(item.get("room", "unspecified")).strip() or "unspecified",
            "task": str(item.get("task", "")).strip(),
            "trade": trade,
            "severity": severity,
            "quote": quote,
        })
    return {"verified": verified, "dropped": dropped}


def group_by_trade(verified: list) -> dict:
    grouped = {}
    for item in verified:
        grouped.setdefault(item["trade"], []).append(item)
    return dict(sorted(grouped.items()))
