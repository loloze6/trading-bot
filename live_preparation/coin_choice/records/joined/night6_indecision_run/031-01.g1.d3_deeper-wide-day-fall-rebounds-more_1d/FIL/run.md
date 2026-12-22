# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: FIL as FILUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- FILUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 4 | 0.09519 | 5.958 |
| w18 | 3 | -0.157572 | -12.024 |
| w19 | 5 | 0.032893 | -1.018 |
| w20 | 6 | -0.086358 | -11.203 |
| w21 | 6 | 0.151278 | 10.746 |
| w22 | 5 | 0.056185 | 7.079 |
| w23 | 2 | -0.150068 | -12.34 |
| w24 | 7 | -0.093875 | -9.554 |
| w25 | 2 | 0.050735 | 2.289 |
| w26 | 1 | -0.036963 | -1.299 |
| w27 | 3 | 0.046032 | 6.303 |
| w28 | 6 | 0.031831 | -0.194 |
| w29 | 5 | 0.036548 | 0.439 |
| w30 | 2 | -0.006216 | -0.199 |
| w31 | 3 | 0.173246 | 8.206 |
| w32 | 7 | 0.060007 | 3.107 |

