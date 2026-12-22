# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XRP as XRPUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XRPUSD: 27 of 32 windows run. 5 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w6 | 4 | -0.001938 | -5.622 |
| w7 | 4 | -0.024624 | -1.902 |
| w8 | 8 | 0.029988 | 4.365 |
| w9 | 2 | -0.017885 | 0.583 |
| w10 | 4 | -0.019928 | -4.971 |
| w11 | 7 | 0.010067 | 33.733 |
| w12 | 2 | -0.002911 | -1.655 |
| w13 | 8 | -0.001514 | 0.338 |
| w14 | 10 | 0.042132 | 11.812 |
| w15 | 6 | -0.021936 | 58.316 |
| w16 | 6 | -0.044508 | 5.96 |
| w17 | 7 | -0.006205 | 0.348 |
| w18 | 8 | 0.035983 | -2.817 |
| w19 | 2 | 0.01162 | 0.523 |
| w20 | 12 | -0.018737 | 11.175 |
| w21 | 2 | 0.00144 | -1.78 |
| w22 | 2 | 0.011176 | -0.055 |
| w23 | 2 | 0.005601 | 0.103 |
| w24 | 3 | 0.024975 | 2.158 |
| w25 | 2 | 0.021567 | 0.948 |
| w26 | 1 | 0.019795 | 12.854 |
| w27 | 8 | 0.0402 | 21.113 |
| w28 | 5 | 0.058444 | -6.599 |
| w29 | 5 | 0.00281 | -8.696 |
| w30 | 2 | 0.003182 | -0.631 |
| w31 | 6 | 0.000363 | 10.528 |
| w32 | 4 | -0.033076 | -5.224 |

