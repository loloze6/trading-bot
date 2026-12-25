# Work 19, part H: the reading (2026-12-25)

The last 17 records of part B, group 2, made again in full. Expected before: `EXPECTED_H.md`. One line per record: `H.csv`. New days: `days/H/`.

**No answer turned: 17 of 17 still confirmed, 17 of 17 still profitable enough.**

| Check | Result |
|---|---|
| Complete (each coin-window asked today is there) | 17 of 17 |
| Old coin-days that differ | 0 of 866,802 (largest gap 0) |
| Old coin-days gone | 1,802: no longer asked by today's rule |

| Records | Coin-windows, net change | t, step 5 | Sharpe, step 6 | Calmar |
|---|---|---|---|---|
| 4 h, dip rebound (`b67713ecd374`) | +185 | 3.58 -> 4.36 | 1.64 -> 1.48 | 1.81 -> 1.49 |
| 4 h, deep dips (`87ca278c6420`) | +185 | 3.59 -> 4.22 | 1.64 -> 1.46 | 1.88 -> 1.51 |
| Daily, calm rise (`e693277f5ab1`) | +89 | 2.32 -> 2.54 | 1.70 -> 2.21 | 2.43 -> 4.71 |
| Daily, rising break (`1b03e8c7f218`) | +43 | 4.50 -> 3.79 | 1.64 -> 1.57 | 1.13 -> 1.02 |
| Daily, near highs (`ddfb86443f19`) | +26 | 4.04 -> 4.11 | 1.61 -> 1.61 | 1.90 -> 1.98 |
| The 12 other daily ones | 0 to +8 | moves of -0.20 to +0.39 | moves of -0.04 to +0.04 | moves of -0.07 to +0.06 |

Net change = present now less present then. It can hide a swap: `dad8c25fc816` shows 0, but 4 coin-windows came back (BCH, DOT, ATOM, GRT) and 4 went (ADA, XMR, two of XRP).

## Against what was expected
- **Wrong on the turns:** about 2 expected in step 5 and about 2 in step 6; none came.
- **Wrong on the t:** a small fall expected; it rose in 11 of 17 (middle change +0.06).
- **Partly right on the 4 h pair:** they moved together, and their Sharpe fell (by 0.16 and 0.18), but their t rose. More coin-windows give more evidence for a slightly weaker result.
- **Right:** old days equal.

## What stays thin
- Sharpe above holding is close to zero in `d707c6341c86` (0.033 -> 0.017) and `9dc29d585281` (0.057 -> 0.033). They pass, barely.
- `8e3a46562162` has the lowest t: 2.25 -> 2.07.
- Calm rise gained the most, on 89 coin-windows that came back in every year from 2016 to 2026. Its jump shows how much its Sharpe depends on which coin-windows are in; it is not a reason to prefer it.

## Limits
- These 17 were picked for part B because they were good on the incomplete record. This says that completing the record does not undo them, not that they are good on new days.
- Many are relatives: the 17 come from 12 first ideas (024-04, 022-04, 030-03, 031-01 and 031-02 give two each). They are fewer than 17 separate proofs.
- Nothing is decided from this: no portfolio, no status changed.

## How it was run
`remake.py` for the first 3, one at a time; the other 14 through the same `make()`, three at once. No failure, no program killed for lack of memory. Read: the 25 coins of `coins.common_record_coins()`, never the four final coins (asserted in `remake.py`); no day after 2026-08-31 (asserted).
