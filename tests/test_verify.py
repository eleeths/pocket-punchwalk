"""Tests for the quote-verification step — the heart of Pocket Punchwalk."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from verify import verify_items, group_by_trade  # noqa: E402

TRANSCRIPT = ("Kitchen first. The outlet cover by the sink is cracked. "
              "Under the sink there is a slow drip from the trap.")


def test_exact_quote_kept():
    r = verify_items(TRANSCRIPT, [
        {"room": "Kitchen", "task": "Replace outlet cover", "trade": "electrical",
         "severity": "low", "quote": "The outlet cover by the sink is cracked"}])
    assert len(r["verified"]) == 1 and not r["dropped"]


def test_hallucinated_quote_dropped():
    r = verify_items(TRANSCRIPT, [
        {"room": "Kitchen", "task": "Fix roof", "trade": "carpentry",
         "severity": "high", "quote": "the roof is leaking badly"}])
    assert not r["verified"] and len(r["dropped"]) == 1
    assert "not found verbatim" in r["dropped"][0]["reason"]


def test_paraphrase_dropped():
    # Close but not verbatim — must still drop. This is the whole point.
    r = verify_items(TRANSCRIPT, [
        {"room": "Kitchen", "task": "Fix drip", "trade": "plumbing",
         "severity": "medium", "quote": "there's a slow drip under the sink"}])
    assert not r["verified"]


def test_whitespace_variation_kept():
    r = verify_items(TRANSCRIPT, [
        {"room": "Kitchen", "task": "Fix drip", "trade": "plumbing",
         "severity": "medium", "quote": "there  is a slow drip\nfrom the trap"}])
    assert len(r["verified"]) == 1


def test_missing_quote_dropped():
    r = verify_items(TRANSCRIPT, [{"room": "Kitchen", "task": "X", "trade": "paint"}])
    assert not r["verified"] and r["dropped"][0]["reason"] == "missing quote"


def test_unknown_trade_and_severity_normalized():
    r = verify_items(TRANSCRIPT, [
        {"room": "Kitchen", "task": "Fix drip", "trade": "wizardry",
         "severity": "extreme", "quote": "a slow drip from the trap"}])
    assert r["verified"][0]["trade"] == "general"
    assert r["verified"][0]["severity"] == "medium"


def test_group_by_trade():
    r = verify_items(TRANSCRIPT, [
        {"room": "K", "task": "a", "trade": "plumbing", "severity": "low",
         "quote": "a slow drip from the trap"},
        {"room": "K", "task": "b", "trade": "electrical", "severity": "low",
         "quote": "The outlet cover by the sink is cracked"}])
    g = group_by_trade(r["verified"])
    assert set(g) == {"plumbing", "electrical"} and len(g["plumbing"]) == 1


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"{len(fns)}/{len(fns)} tests passed")
