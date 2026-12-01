# Pocket Punchwalk

**Dictate a walkthrough. Get a punch list you can trust — because code checked every word.**

Built solo by Emmanuel Montelongo for the Muse Ember Hackathon (Cerebral Valley × Meta, Nov 23 – Dec 2, 2026). Runs on **Muse Ember only** (`muse-ember-1.0` via the Meta Model API).

## What it does

A landlord, inspector, or contractor walks a rental unit, home, or job site and talks: *"Kitchen — outlet cover by the sink is cracked… under the sink there's a slow drip from the trap…"* Pocket Punchwalk returns a punch list grouped and routed by trade (electrical, plumbing, paint, carpentry, drywall, flooring, cleaning, and more), each item with its room, severity, and the inspector's own words quoted as evidence.

## The pattern: the model proposes, code disposes

Every item Ember proposes must carry a **verbatim quote** from the transcript. Deterministic code (`verify.py`, no model involved) checks that the quote is an exact substring of the transcript:

- ✅ Quote matches → item goes on the list, with the quote shown as proof.
- ❌ Quote is paraphrased, invented, or missing → item is **dropped, and the drop is displayed** in the output with its reason. Nothing is silently hidden.

This is the architecture that won the October Meta hackathon (Punchwalk, Gatekeeper, Playtest Agent): never let the model have the last word.

## Cost

Ember pricing (≤200K-token prompts): $0.10 / 1M input, $0.50 / 1M output. Reasoning is pinned to `minimal` (Ember's default is max — that default is the budget trap) and output is terse JSON. **Measured live, Dec 1, 2026:** the sample walkthrough below ran end-to-end for **$0.000610** (330 input / 1,153 output tokens) — 14 items proposed, 14 verified, 0 dropped. Full prompt/token trace: [`submission/live_trace.md`](submission/live_trace.md); rendered output: [`samples/live_output.md`](samples/live_output.md). The verifier itself is free: it's just code.

## Run it

```bash
# Web app (standard library only, no dependencies)
META_API_KEY=<key> python3 app.py 8790        # open http://localhost:8790

# CLI
META_API_KEY=<key> python3 cli.py samples/walkthrough.txt

# Offline replay demo — recorded proposals through the same verifier, $0 spend
python3 cli.py samples/walkthrough.txt --offline samples/sample_proposals.json

# Tests for the verification step
python3 tests/test_verify.py                  # 7/7
```

Dictation in the web app uses the browser's built-in speech recognition when available; pasting a transcript always works.

## Files

- `punchwalk.py` — the single Ember call (minimal reasoning, terse JSON) + cost accounting
- `verify.py` — the deterministic quote verifier and trade grouper
- `app.py` / `static/index.html` — the web app
- `cli.py` — command-line path, including the offline replay mode
- `samples/` — sample walkthrough, recorded proposals, offline demo output (13 verified, 2 dropped — the drops are the demo), and the live run output
- `submission/` — the Cerebral Valley submission packet and the live prompt/token trace
- `tests/test_verify.py` — 7 tests: exact quotes kept, paraphrases and hallucinations dropped

## Honest limits

Text in, list out — no photo or video analysis. A quote proves the inspector *said* it, not that the defect is real; a human still walks the unit. Items the model misses entirely can't be verified into existence — the drop log shows overreach, not underreach.
