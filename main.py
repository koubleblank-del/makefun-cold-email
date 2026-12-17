"""Cold Email Formula Any Sales Team Can Send: one reusable formula, copy-paste ready."""

import os

FORMULA = """SUBJECT (pick one):
1. [FirstName], quick idea for [Company]'s [pain point]
2. [Peer] cut [metric] by [X%] — worth a look?
3. Saw [trigger event] — one thought

Hi [FirstName],

Saw [Company] just [trigger: hired/launched/expanded] — congrats. Teams at that stage usually hit [pain point] right as it starts costing real money.

We help [similar companies] fix that: [Product] [one-line outcome], and [Peer Company] saw [result] in [timeframe].

Worth 15 minutes this week? I'll bring [specific deliverable: a teardown / two fixes you can use either way] — no pitch deck.

[Your Name], [Title] · [phone]

P.S. Not your area? A pointer to whoever owns [function] earns my thanks and zero follow-ups.

FOLLOW-UP (3 days later) — Subject: Re: [original]
[FirstName], floating this up. If [pain point] isn't a priority, reply "later" and I'll check back next quarter. If it is, 15 minutes shows how [Peer] got [result]. Either way, one word back helps."""


def main() -> None:
    # Keep the formula under the 1000-character cap even if edited later.
    assert len(FORMULA) <= 1000, len(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
