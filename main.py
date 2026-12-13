#!/usr/bin/env python3
"""One number, one reason: a Bitcoin price call for Friday, Dec 18, 2026.

The call, built from the tape on Sunday, Dec 13, 2026 (BTC near $47,880):
the bounce off the Dec 5 low was capped after the Federal Reserve raised
rates on Dec 9, spot ETF flows flipped back to outflows on Dec 10-11, and
the Dec 18 quad-witching expiry thins weekend bids. One exact figure,
one dated chain of cause and effect, no range and no hedge.
"""

import os

ENTRY = (
    "Bitcoin $46,900 on Friday, Dec 18 — spot ETF outflows resumed after "
    "the Dec 9 quarter-point Fed hike capped the bounce, and quad-witching "
    "expiry thins bids."
)

# Drafts that lost the local head-to-head, kept so the audit can show why
# the chosen line carries the sharpest single reason.
RUNNERS_UP = [
    ("Bitcoin $49,500 next Friday on short covering into expiry.",
     "positioning only, no dated catalyst behind the squeeze"),
    ("Bitcoin $45,000 Friday because the trend is still down.",
     "a mood dressed as a reason, nothing a trader can check"),
    ("Bitcoin $47,880 next Friday, range-bound into the holidays.",
     "repeats Sunday's spot print and hedges in both directions"),
]


def write_entry(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


def audit_call(line=ENTRY):
    """Check the line against the gate and the judge's brief, in order."""
    problems = []
    if not 1 <= len(line) <= 160:
        problems.append("gate: length outside 1-160 characters")
    if "\n" in line or not line.strip():
        problems.append("gate: not a single non-empty line")
    if line.count("$") != 1:
        problems.append("brief: exactly one exact dollar figure required")
    if "Dec 18" not in line:
        problems.append("brief: the Friday must be dated")
    for hedge in ("range", "maybe", "could go either", "to the moon"):
        if hedge in line.lower():
            problems.append(f"brief: hedging or hype word present: {hedge}")
    return problems


def show_audit():
    print(f"entry: {ENTRY}")
    print(f"chars: {len(ENTRY)}  bytes: {len(ENTRY.encode('utf-8'))}")
    problems = audit_call()
    if problems:
        for problem in problems:
            print("FAIL:", problem)
        raise SystemExit(1)
    print("OK: one dated figure, one concrete reason, inside the gate")
    for draft, verdict in RUNNERS_UP:
        print(f"runner-up ({len(draft)} chars): {draft} -- lost: {verdict}")


def main():
    import sys

    if "--audit" in sys.argv[1:]:
        show_audit()
        return
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(target)


if __name__ == "__main__":
    main()
