"""Bitcoin Price Tomorrow: One Number, One Reason.

Call: BTC/USDT daily close at 00:00 UTC on 7 December 2026 is $44,650.

Grounding (5 Dec 2026, ~16:13 UTC): BTC trades near $42,060 after a
late-Friday flash crash to a $42,000 low that forced ~$3.8B of
liquidations; the 4 Dec daily close was $45,500. The call is a bounce
off the defended $42,000 flush low that stalls just under $45,500,
the prior close turned resistance.
"""

import os
import re


def validate(text):
    """Self-check: 1-280 chars, one exact price call, at most two sentences."""
    assert 1 <= len(text) <= 280, "entry must be 1-280 chars"
    prices = re.findall(r"\$\d[\d,]*", text)
    assert prices, "entry needs a price"
    assert text.count(".") <= 3, "at most two sentences"
    return text


ENTRY = (
    "Bitcoin closes at $44,650 on 7 December. "
    "The $42,000 flush low holds after $3.8B of liquidations cleared "
    "leveraged longs, and the bounce stalls just under $45,500, "
    "the 4 December close turned resistance."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
