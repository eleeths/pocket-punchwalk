"""Pocket Punchwalk CLI: python3 cli.py <transcript.txt> [--offline sample_proposals.json]

Live mode needs META_API_KEY in the environment. --offline replays a recorded
model proposal through the same verification layer with zero API spend.
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verify import verify_items, group_by_trade  # noqa: E402


def render(result, by_trade):
    lines = ["# Pocket Punchwalk — punch list", ""]
    for trade, items in by_trade.items():
        lines.append(f"## {trade} ({len(items)})")
        for it in items:
            lines.append(f"- [{it['severity']}] {it['room']}: {it['task']}")
            lines.append(f'  > "{it["quote"]}"')
        lines.append("")
    if result["dropped"]:
        lines.append(f"## Dropped by verifier ({len(result['dropped'])}) — shown honestly, not hidden")
        for d in result["dropped"]:
            q = (d["item"] or {}).get("quote", "(no quote)") if isinstance(d["item"], dict) else "(invalid)"
            lines.append(f'- "{q}" — {d["reason"]}')
    return "\n".join(lines)


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    transcript = Path(args[0]).read_text()
    if "--offline" in args:
        proposals = json.loads(Path(args[args.index("--offline") + 1]).read_text())
        result = verify_items(transcript, proposals)
        print(render(result, group_by_trade(result["verified"])))
        print(f"\nverified {len(result['verified'])} · dropped {len(result['dropped'])} · cost $0 (offline replay)")
        return 0
    key = os.environ.get("META_API_KEY", "")
    if not key:
        print("META_API_KEY not set — refusing to run without a key. Use --offline for a replay demo.")
        return 1
    from punchwalk import process
    out = process(transcript, key)
    result = {"verified": out["verified"], "dropped": out["dropped"]}
    print(render(result, out["by_trade"]))
    print(f"\nmodel {out['model']} · proposed {out['proposed']} · verified {len(out['verified'])} "
          f"· dropped {len(out['dropped'])} · tokens {out['usage']} · est. cost ${out['estimated_cost_usd']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
