# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 11 | -0.012032 | -8.238 |
| w17 | 5 | 0.002618 | -4.275 |
| w18 | 12 | 0.005088 | 0.755 |
| w19 | 8 | -0.001228 | -2.731 |
| w20 | 1 | 0.033831 | 7.276 |
| w21 | 6 | 0.002499 | 3.502 |
| w22 | 4 | 0.043299 | 0.377 |
| w23 | 3 | -0.016188 | 5.532 |
| w24 | 10 | 0.036781 | 11.784 |
| w25 | 6 | 0.032402 | 0.293 |
| w26 | 1 | 0.062914 | 2.939 |
| w27 | 5 | 0.021891 | 22.541 |
| w28 | 5 | 0.055124 | -8.826 |
| w29 | 4 | 0.004077 | 1.209 |
| w30 | 2 | -0.020331 | 1.421 |
| w31 | 9 | -0.002113 | 4.552 |
| w32 | 8 | 0.012492 | 14.755 |

