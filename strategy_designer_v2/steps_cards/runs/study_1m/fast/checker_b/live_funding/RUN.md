# Checker B: the bot's funding at Kraken's own rates: HOLDS (2026-12-25)
By my own code, positions of the bot's 24 coins at live size, 2022-01 to 2026-08-31; the author's tables opened only after my figures.

| Points of the account a year | 2022 | 2023 | 2024 | 2025 | 2026 | **All** | Claimed |
|---|---|---|---|---|---|---|---|
| v8, change | +0.65 | -0.38 | -1.55 | +0.27 | 0 | **-0.214** | -0.21 |
| its longs; shorts | +1.01; -0.36 | -0.10; -0.28 | -1.44; -0.10 | +0.39; -0.12 | 0 | -0.03; -0.19 | |
| v28, change | +0.66 | -0.36 | -1.34 | +0.49 | 0 | **-0.117** | -0.12 |
| its longs; shorts | +1.23; -0.57 | -0.03; -0.33 | -1.24; -0.10 | +0.57; -0.07 | 0 | +0.11; -0.23 | |
| 2025 hour by hour (checker A's positions), v8; v28 | | | | +0.28; +0.43 | 0 | | the same |

- **The unit is per hour.** In the 4-hour time Kraken's day moves 1.06 times Binance's on bitcoin's older contract and 0.91 on ether's when read per hour, 0.26 and 0.23 per row; in the hourly time after, 1.16 and 0.91. On the PF_ contracts of the bot's coins: 0.65 per hour, 0.16 per row, 0.71 after. My earlier leaning to "per 4 hours" (`carry_check/unit.py`) was wrong. So dig 20's figure for 2022 on Kraken is -5.8 % (less the bill -7.8), not -3.4. My third test (the ceiling) says nothing: the ceiling itself changed.
- **The levels were not counted again:** +23.8 to +23.5 and +34.0 to +33.8 follow from the change (0.21 x 1.24 = 0.27; 0.12 x 1.34 = 0.16). The +23.8 and +34.0 themselves rest on finding 74's own costs; on the day files' costs I get 19.3 to 19.0 and 20.0 to 19.9 at live size.
- **Say 2024 apart:** the small average hides a year at -1.55 (v8) and -1.34 (v28), covered by 2022 and 2025.
- **Where no funding is charged at all** (steps 5 and 6, `combine`): at Kraken's own rates it takes 1.5 points a year from v8 at live size, 1.3 from v28 (2024: 4.8 and 4.4). Larger than the change checked here.
- Shared with the author: the position files, not made again; the file before a coin's Kraken perpetual existed.

`PLAN.md` (before), `rates.py`, `unit.py` -> `unit.txt`, `count.py` -> `count.txt`.
