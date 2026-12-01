# Pocket Punchwalk — live Ember run trace

Submission evidence: one live `muse-ember-1.0` chat completion via the Meta Model API, run Dec 1, 2026.

- Endpoint: `https://api.meta.ai/v1/chat/completions`
- Model: `muse-ember-1.0`
- Prompt tokens: 330 · Completion tokens: 1153 (incl. 444 reasoning) · Total: 1483
- Estimated cost: $0.000610 (Ember list: $0.10/1M in, $0.50/1M out)
- Result: 14 proposed → 14 verified → 0 dropped by the quote verifier
- Spend source: Meta Model API account credit balance (hackathon credits) — no card charge.

## System prompt

```
You extract punch-list items from a property walkthrough transcript. Reply with ONLY a JSON array. Each element: {"room": "...", "task": "...", "trade": "electrical|plumbing|hvac|paint|carpentry|drywall|flooring|appliance|cleaning|landscaping|general", "severity": "low|medium|high", "quote": "..."} The quote MUST be copied word-for-word from the transcript — it will be checked character-by-character and the item discarded if it does not match. One item per distinct defect or job. No commentary, no markdown fences.
```

## User message (walkthrough transcript)

```
Okay, walking unit 4B. Kitchen first. The outlet cover by the sink is cracked and one of the outlets is dead. Under the sink there is a slow drip coming from the trap. The kitchen faucet handle is loose too. Moving to the bathroom. The toilet runs every few minutes like the flapper is worn out. There's a cracked floor tile by the tub and the grout around the tub needs to be redone. Bedroom one, the ceiling has a water stain about a foot wide and the paint is bubbling. The closet door is off its track. Living room, one window blind is broken and won't go up, and there's a hole in the drywall behind the front door where the knob hit it. The smoke detector in the hallway is beeping with a low battery. Front door lock sticks, you have to jiggle the key. And the whole place needs a deep clean before anyone moves in, carpets especially.

```

## Verified items (quote-checked against the transcript)

- [electrical/low] kitchen: Replace cracked outlet cover by the sink — "The outlet cover by the sink is cracked and one of the outlets is dead."
- [electrical/medium] kitchen: Repair dead outlet by the sink — "The outlet cover by the sink is cracked and one of the outlets is dead."
- [plumbing/medium] kitchen: Fix slow drip from trap under the sink — "Under the sink there is a slow drip coming from the trap."
- [plumbing/low] kitchen: Tighten loose kitchen faucet handle — "The kitchen faucet handle is loose too."
- [plumbing/medium] bathroom: Replace worn toilet flapper causing toilet to run — "The toilet runs every few minutes like the flapper is worn out."
- [flooring/low] bathroom: Replace cracked floor tile by the tub — "There's a cracked floor tile by the tub"
- [flooring/low] bathroom: Redo grout around the tub — "the grout around the tub needs to be redone."
- [paint/medium] bedroom one: Repair ceiling water stain and bubbling paint — "the ceiling has a water stain about a foot wide and the paint is bubbling."
- [carpentry/low] bedroom one: Reinstall closet door on its track — "The closet door is off its track."
- [general/low] living room: Repair broken window blind that won't go up — "one window blind is broken and won't go up"
- [drywall/low] living room: Repair hole in drywall behind front door — "there's a hole in the drywall behind the front door where the knob hit it."
- [electrical/low] hallway: Replace low battery in smoke detector — "The smoke detector in the hallway is beeping with a low battery."
- [general/medium] front door: Fix sticking front door lock — "Front door lock sticks, you have to jiggle the key."
- [cleaning/medium] whole unit: Deep clean whole place, carpets especially — "the whole place needs a deep clean before anyone moves in, carpets especially."

## Dropped items

None in this live run. Drop behavior is proven by `samples/demo_output.md` and `tests/test_verify.py`.