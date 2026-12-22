# Backtest of 031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1.d3_deeper-wide-day-fall-rebounds-more_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 5 | -0.050512 | -2.028 |
| w7 | 3 | 0.048512 | 3.055 |
| w8 | 4 | 0.008894 | -6.033 |
| w9 | 6 | 0.193225 | 23.557 |
| w10 | 6 | 0.248111 | 21.826 |
| w11 | 3 | 0.139051 | 7.098 |
| w12 | 2 | -0.064638 | -8.717 |
| w13 | 5 | 0.135536 | 8.3 |
| w14 | 1 | 0.122727 | 2.298 |
| w15 | 3 | 0.21962 | 18.412 |
| w16 | 3 | 0.085339 | 10.362 |
| w17 | 3 | -0.012426 | -2.359 |
| w18 | 4 | 0.151274 | 9.607 |
| w19 | 7 | 0.149935 | 12.716 |
| w20 | 6 | 0.02601 | 0.58 |
| w21 | 5 | 0.301508 | 36.252 |
| w22 | 5 | 0.137303 | 14.17 |
| w23 | 1 | -0.09735 | -2.957 |
| w24 | 1 | 0.007557 | 0.246 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.021615 | 1.546 |
| w27 | 3 | -0.129879 | -7.794 |
| w28 | 4 | 0.037744 | 2.812 |
| w29 | 4 | 0.030724 | 2.901 |
| w30 | 2 | 0.131916 | 6.736 |
| w31 | 5 | 0.202023 | 11.014 |
| w32 | 3 | -0.025197 | -2.629 |

