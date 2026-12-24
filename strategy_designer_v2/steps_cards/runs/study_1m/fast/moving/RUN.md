# Direction 21: `moving`, a list of coins that moves (started 2026-12-24, 02:20 Paris)

Question: **would the bot do better on the coins most traded at each date than on its fixed list?** A measure on 2022-01-01 to 2024-12-31; nothing from 2025 on is fetched or read; no portfolio is built.
Same session and branch as directions 6 and 14. The engine runs from a private copy, by direction 1's method (`scales/bot_at_the_time_howto.md`); not one line of shared code is changed.

## Rules, committed before any result
- **What is run:** the strategies the replay without hindsight held in 2022 to 2024 (56 daily, 4 of 4 hours, 10 hourly), their windows and weights unchanged. They read prices, volume and trades only (checked in their configs).
- **Prices, the same for every list:** Binance's dollar perpetual; before its first day, Binance spot of the same coin (needed for warm-up; kept only if the two prices agree within 5 % where they meet, and only after the last hole of 3 days or more, so that
  a ticker used again, such as LUNA, is not joined to another coin). Funding: Binance's own.
- **Lists** (`lists.py`). (a), the main one: the 25 most traded over the quarter before, renewed each quarter, dead ones in, listed 90 days. (b): the same among coins whose Kraken contract was open that day (from 2022-Q2; upper figure, removed contracts missing).
  Beside: **fixed**, the 25 research coins of the replay (the bot has 24 of its own; the replay was made on these).
- **A coin that dies while held stays in, with its loss.** The engine's own rule leaves out every window a coin does not finish: the dead would vanish without their loss. So after its last bar a coin is carried at its last price, and it counts until the
  day after its last bar, when its position is sold.
- **The account:** equal shares over the day's coins that could be run; entering or leaving the list is a trade of the position held. Costs on 82 % of the trades (as the bot sends): 9.5 bps for the 12 most traded of the quarter before, 15 for the others, in every list.
- **Worth a proposal only if** (a) has a Sharpe at least 0.2 above fixed over 2022 to 2024, and not lower in more than one of the 3 years. Shown: % a year at a 20 % worst fall, the error of the difference (30-day blocks drawn again, both books on the same
  blocks, 2,000 draws), ours and the others inside (a), and fixed on (b)'s days.
- **Partial:** daily and 4-hour strategies first; the table is named partial, and the hourly ones can change it.
- **Leans towards the fixed list:** the strategies were confirmed on these coins, and the coins were picked as alive in 2026. So a win of (a) says more than a loss.
- **Check:** fixed, on these prices, must look like the replay's own days of 2022 to 2024 (correlation 0.8 or more), else nothing is judged.
- **Expected:** (a) is worse or equal; its error is larger than 0.2, so the answer may be "cannot tell".
