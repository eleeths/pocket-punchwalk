# Pocket Punchwalk — Cerebral Valley submission (READY — live run done Dec 1, form submission pending)

Event: Muse Ember Hackathon — https://cerebralvalley.ai/e/muse-ember-hackathon
Submit URL (from official waiver): https://cerebralvalley.ai/e/muse-ember-hackathon/hackathon/submit
Deadline: Dec 2, 2026, 9:00 PM ET. Submission requires: public GitHub repo link, a 3-minute demo video, and a prompt/token trace as proof of Ember usage and amount spent.

## Status as of Dec 1, 2026
- Application: **APPROVED** (verified live Nov 27 on Cerebral Valley, signed in as Emmanuel Montelongo). Submission form is open.
- Credit: **verified live Dec 1** — the Meta Model API account carries a spendable credit balance (Emmanuel states $124.00; live calls succeed, no 402). Spend rule honored: credit only, never his card.
- Live run: **DONE Dec 1** — one live `muse-ember-1.0` walkthrough, 1,483 tokens, **$0.000610**, 14 proposed / 14 verified / 0 dropped. Trace: `live_trace.md` in this folder. Tests re-run: 7/7 pass.
- Remaining at form time (parent agent, browser): Team ID + Muse Ember usage-dashboard screenshot from the signed-in session, X post, final submit.

## Title
Pocket Punchwalk — the punch list that has to quote you

## Description
Pocket Punchwalk turns a dictated property walkthrough into a trade-routed punch list. A landlord, inspector, or contractor walks a unit and talks; Muse Ember extracts each defect with its room, trade, severity — and a verbatim quote of the inspector's own words. Deterministic code then verifies every quote character-by-character against the transcript. Items that can't prove themselves are dropped, and the drops are shown in the output, not hidden. The model proposes; code disposes.

## What it does
- Paste or dictate a walkthrough transcript in a phone-friendly web page (or use the CLI)
- One Ember call returns structured items grouped by trade: electrical, plumbing, HVAC, paint, carpentry, drywall, flooring, appliance, cleaning, landscaping, general
- Every kept item displays its verbatim evidence quote; every dropped item is listed with the reason it failed verification

## How Ember is used
Single `muse-ember-1.0` chat completion per walkthrough via the Meta Model API, reasoning effort pinned to minimal, terse JSON output. All verification, grouping, and routing is deterministic local code — free, instant, and impossible for the model to talk its way around.

## Cost per walk
Measured live Dec 1, 2026: **$0.000610 per walkthrough** (330 in / 1,153 out tokens at Ember list prices $0.10/1M in, $0.50/1M out) — under a tenth of a cent. Total hackathon spend to date: $0.000610 (see PROJECT_NOTES.md spend log).

## Demo
- Offline replay demo in repo: `samples/demo_output.md` (13 items verified, 2 hallucinated items dropped and shown)
- Live run output in repo: `samples/live_output.md`; prompt/token trace: `submission/live_trace.md`
- Demo video: `submission/demo.mp4` — DONE Dec 1: 2:10, H.264 High/yuv420p, recorded from the real app running the live walkthrough (upload this file in the form; it is not in the GitHub repo — the connector snapshot path is text-only)
- GitHub repo: staged + secret-scanned at ~/workspace/pocket-punchwalk/; repo creation is blocked for the GitHub App integration (403) — an empty public `pocket-punchwalk` repo must be created under eleeths in a browser first, then the staged tree pushes in one snapshot
