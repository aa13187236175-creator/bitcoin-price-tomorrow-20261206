#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason -- make.fun entry.

Running this program produces the entry file the competition scores:
a single exact Bitcoin price call for the Binance BTC/USDT daily close,
plus one sentence of concrete reasoning. The file lands at
/output/entry.txt, or at $MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

# Call grounded 6 Dec 2026: BTC ~$43,100 after a -28% week; the Dec 5 low
# $40,832 held, and $45,000 is the first resistance above.
ENTRY = "$44,150. Bitcoin bounces off the $40,832 washout low: a -28% week flushed the leverage, shorts cover into the Sunday close, and the first leg up stalls just under $45,000."


def entry_text():
    """Return the exact text that is submitted as the entry."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
