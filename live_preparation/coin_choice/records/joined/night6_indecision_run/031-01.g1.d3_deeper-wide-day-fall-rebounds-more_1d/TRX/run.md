# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.019001 | 0.937 |
| w16 | 3 | 0.021157 | 2.145 |
| w17 | 3 | -0.039931 | -3.318 |
| w18 | 4 | 0.108765 | 8.487 |
| w19 | 8 | 0.037854 | 1.926 |
| w20 | 7 | 0.178506 | 20.151 |
| w21 | 8 | 0.145048 | 11.946 |
| w22 | 5 | 0.091953 | 11.246 |
| w23 | 5 | -0.161273 | -13.859 |
| w24 | 6 | 0.221072 | 20.831 |
| w25 | 9 | 0.120355 | 11.816 |
| w26 | 6 | -0.074158 | -7.571 |
| w27 | 6 | -0.02065 | 2.594 |
| w28 | 6 | 0.120679 | 6.727 |
| w29 | 3 | -0.051255 | -2.854 |
| w30 | 2 | 0.003151 | -0.816 |
| w31 | 6 | 0.08413 | 3.978 |
| w32 | 6 | 0.058146 | 1.077 |

