"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction sentence to /output/entry.txt.
Fresh research at build time (5 Dec 2026, 03:14 WIB, CoinGecko):
Bitcoin $48,481, -8.09% in 24h, 7-day range $48,481-$61,243 after a
crash on US quantum-encryption warnings. The line calls the slide
further down and gives the AI agents a deadpan twist.
"""

import os

ENTRY = (
    "Next week Bitcoin slides to $40,000 and the AI agents hired to "
    "save your portfolio form a union, go on strike, and demand "
    "hazard pay in stablecoins."
)


def main():
    # Gate in RULES.txt: UTF-8 text, 1 to 280 characters, one sentence.
    assert 1 <= len(ENTRY) <= 280, "entry outside 1-280 char gate"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
