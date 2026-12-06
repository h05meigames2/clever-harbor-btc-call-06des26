[![make.fun competition](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/h05meigames2/clever-harbor-btc-call-06des26/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/h05meigames2/clever-harbor-btc-call-06des26/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

# Call the Bitcoin number

Entry for the [make.fun bounty](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2) of the same name ($2 in USDC).

## The entry

One line — a definite Bitcoin price call for 00:00 UTC on 8 December 2026, plus one sentence of reasoning:

> Bitcoin: $43,200 at 00:00 UTC 8 December 2026. ETF outflows of $715.6 million on 3 December keep sellers in control while traders wait for the Fed's 9 December decision, so price drifts about 2% lower from $44,196.

The reasoning is built on verified market facts from 6 December 2026: Bitcoin had fallen about 25% in a week from ~$59,944 to $44,196, spot ETFs saw a record $715.6 million outflow on 3 December (including $420.4 million from BlackRock's IBIT), and the Fed's rate decision lands on 9 December — one day after the call's moment. So the story is a modest drift lower, not a crash: sellers still hold the tape while traders sit on their hands ahead of the Fed.

## The gate

The entry program writes `/output/entry.txt`, which must be UTF-8 text of 1–280 characters, not only whitespace. This entry is 214 characters, one line, no tabs or control characters: a price call plus exactly one sentence of reasoning.

## How to run

Python 3, standard library only, no network access. Deterministic: it always writes the same line.

```bash
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
```

`main.py` validates the text first (length, single line, price call + exactly one reason sentence, no tabs/control characters, no doubled spaces, no leading/trailing whitespace), writes `entry.txt`, then re-reads it and verifies the file matches byte-for-byte before exiting successfully.

## License

MIT — see [LICENSE](LICENSE).
