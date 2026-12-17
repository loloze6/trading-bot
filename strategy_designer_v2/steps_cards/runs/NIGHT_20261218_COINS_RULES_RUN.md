# Night of 2026-12-18, session E: the coins and the workflow's rules

Branch `night20261218-coins-rules`, from the working branch `ccr-6624e33e-aakrpv` at `1ba472b8d50`. Brief:
`night_20261218/prompts/00_common.md` and `E_coins_rules.md`.

## State (read first when resumed)
- **Done:** nothing yet.
- **Running:** the fetch of the 18 venue coins' price files (task 2), a background job in this container
  (`live_preparation/coin_choice/helper/coin_choice.py prices`, log in the scratchpad).
- **Next:** task 1, the draw: the seed is written before the draw (this commit), then the universe at the draw, the
  eligible coins, the draw, the data of each new final coin.

## The need (re-read at each stage)
**Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.**

## The five tasks
| # | Task | Status |
|---|---|---|
| 1 | the new final draw, prepared for session A | in progress |
| 2 | the 25 coins' price files stored | fetch running |
| 3 | three gaps in the workflow's rules | not started |
| 4 | why v8's five reference tests fail | not started |
| 5 | why line 7.d did not run on 135-02.b1 | not started |

## Task 1: the new final draw
**The seed, written before the draw (2026-12-17 23:45 UTC): `20261218`** (the draw's date, as the draw of 2026-11-26
used `20261126`). The rule is `common/coins.md`'s: `random.Random(seed)`, the categories in the table's order, each
category's eligible coins sorted by name, one `choice` each.
