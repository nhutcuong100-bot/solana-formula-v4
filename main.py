#!/usr/bin/env python3
"""Daily Solana research formula (regime-table).

Writes one workflow-formula text to /output/entry.txt.
No network access at run time: the entry is a fixed, pre-written formula.
"""

import os

ENTRY = (
    "07:00 UTC: classify regime first. SOL 24h range <3% and DEX vol <0.8x 7d median = CALM; "
    "3-8% or 0.8-2x = TREND; >8% or >2x = VOLATILE; SOL -15%/24h = CRASH. Row sets the day. "
    "CALM: Birdeye price + DefiLlama TVL hourly, alert SOL \u00b15%. "
    "TREND: add Jupiter quotes + Helius whale transfers every 15m, alert \u00b13% or whale >$1M. "
    "VOLATILE: poll Birdeye/Jupiter 5m, alert \u00b12% to Telegram + PagerDuty. "
    "CRASH: Helius + Birdeye 1m, alert whale -$500k to PagerDuty. "
    "Dedup key once/4h. Birdeye 60 req/min, $5/day cap then hourly. "
    "Missing feed: retry 3x/30s, then page on-call, log loudly, never silent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
