#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one committed Bitcoin price call.

Writes a single line (1-160 chars) to /output/entry.txt: direction, level
and the read behind it, grounded in the live market as of 2026-12-05 ~01:00 UTC:
BTC ~$45,000 after crashing to $42,000 intraday, down ~14% in 24h and ~19%
in a week, below the ~$52,500 realised price for the first time in ~3 years,
on quantum-security fears and record spot-ETF outflows.
"""

import os

CALL = (
    "Bitcoin retests $42,000 before $50,000: the quantum-scare flush wiped "
    "leveraged longs, $44,000 held, but record ETF outflows show "
    "dip-buyers are spent."
)


def main() -> None:
    text = CALL.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"call is {len(text)} chars, must be 1-160")
    if "\n" in text or text != text.strip():
        raise ValueError("call must be a single clean line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
