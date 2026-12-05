"""Bitcoin Closing Price on 7 December — make.fun bounty entry.

Writes one exact BTC/USDT daily-close call for 7 December 2026, plus one
sentence of concrete reasoning, to /output/entry.txt.

Deterministic: standard library only, no network, no input, same bytes
on every run.
"""

import os

ENTRY_TEXT = (
    "$42,418 \u2014 Bitcoin closes just above the $42,000 shelf that absorbed "
    "the $40,833 liquidation sweep as Coinbase spot bids keep stacking "
    "beneath it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
