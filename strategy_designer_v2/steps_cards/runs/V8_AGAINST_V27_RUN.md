# v8 against v27 on the same footing (2026-12-21)

**Asked by the operator (2026-12-21):** "we pushed back v27 on 110 recent days by comparing two portfolio on such
period. On the 10 previous years (almost 30times longer) v27 was beating v8. Do you find it fair? ... We need a fair
logic on which decision should be taken by which test."

**What was unfair in the reading of the same day:** (1) one 110-day stretch chose between two versions; (2) the
returns were shown at different sizes (v27's weights add to 1.0, v8's to 1.97, and v27 is meant to be sized up about 4
times more). No expected outcome was written before this measure.

**Correction (2026-12-21, found by the next designer session, verified here): the table of section 1 has holes.** On five
of the 24 live coins (XLM, SOL, UNI, LINK, SHIB) only 9 of v27's 37 strategies have a record (35 % of its weight; 140
strategy-coin pairs missing); v8's 15 have all theirs. On the 19 other coins (v27: 60 pairs missing there): v8 +43.8 %
a year, Sharpe 2.12, fall 17.7 %; v27 **+65.4 %**, 2.65, 13.2 %; from 2022, +23.9 % against +39.2 %. v27 still leads;
its figure on the 24 coins is not known. **And v27 cannot start on the bot:** 022-04 (1.06 % of its weight) asks for 1,880 days
of history (the next longest 962, v8's own longest 962), more than Kraken's perpetuals have (at most 1,735 days, that session's count).

## 1. As they would trade live (`v8_against_v27/compare.py`)
The live file of v8; v27's written by the standard tool (`trading-bot/live/tools/portfolio_from_research.py`, in a
scratch folder; nothing under `trading-bot/portfolios/`). Both: the 24 live coins, 538 USD, the same accepted fall
(40 %, sized for 20 %), measured costs, whole units. 2016 to 2026-08-31, 3,864 days.
| | v8 | v27 |
|---|---|---|
| Return a year | +44.5 % | **+58.3 %** |
| Worst fall | 17.4 % | **13.1 %** |
| Sharpe | 2.15 | **2.65** (gap 0.51, error 0.16) |
| From 2022: return a year / Sharpe | +26.4 % / 1.48 | **+34.0 % / 1.90** (gap 0.42, error 0.25) |
| Money in the market, mean / highest day | 20 % / 115 % | 21 % / 130 % |
| Traded a day, share of the account | 14 % | 32 % |
| Held positions rounded to nothing at 538 USD | 8.7 % | 12.1 % |

| Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (Aug) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v8 | +36.8 | +134.8 | +20.7 | +28.1 | +102.8 | +65.3 | +2.3 | +63.7 | +78.4 | -0.5 | -0.5 |
| v27 | +59.5 | +130.4 | +48.5 | +61.8 | +125.6 | +67.9 | +28.3 | +48.2 | +84.3 | +13.1 | -2.3 |

**In sample for both, and more so for v27:** its strategies were chosen among 290 candidates by runs that read these
years, v8's among 122.

## 2. What 110 days can say (research records, 25 coins)
- v8 ahead of v27 on Sharpe in 26 % of all 110-day stretches of 2016-2026 (29 % from 2022).
- Ahead by as much as on 2026-09-01 to 12-19 (1.60): 4 % of them (10 % from 2022). Unusual, not impossible.
- v27's +0.64 % is an ordinary stretch for v27: its 25th percentile over all years, its 43rd from 2022.
- The same days at the same long-run risk (each sized to a 20 % worst fall of 2016-2026): v8 +17.5 % (fall 6.6 %),
  v27 +5.7 % (fall 8.3 %); holding the coins -17.9 %.
- The ten years and the 110 days read together, Sharpe: v27 2.47 against 2.00; from 2022, 1.69 against 1.39.

## 3. The building rules, without hindsight (measured before, `A1220_NEXT_VERSION_RUN.md`)
The walk-forward judge, 2018-2026, the direction run left out: the new rule +54.5 % a year at a 20 % fall against
+38.4 % for the rule of v18 to v24, above in 17 of 24 windows; 2026 against it (-6.1 % against +2.1 %). v8's own rule
on the strategies of its time: +26.3 % (`../orchestration/combine/portfolios/v8/honest.json`; another pool, so not
side by side). v8's rule on the same pool as the new one: started this evening, stopped unfinished, no figure.

## 4. Not measured
The host's load with v27 (888 strategy-coin pairs against 360: the warm-up and the hourly decision); funding; the
live mode with v27's file. These are the live preparation's.

## 5. Decided (the operator, 2026-12-21: "Yes")
The three tests and what each decides: `../orchestration/combine/card.md`, "Which version trades". Read by them: 1 v27,
2 v27, 3 not stopped. Then: "v27 replaces v8". **To be taken again:** the
version was chosen before anyone asked whether it can be traded (the correction above); the path from a strategy to live is
with the operator.
