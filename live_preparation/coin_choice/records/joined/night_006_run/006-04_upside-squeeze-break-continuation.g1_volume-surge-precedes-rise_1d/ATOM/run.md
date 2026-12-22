# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 26 | 0.045179 | 17.482 |
| w13 | 26 | -0.021327 | -14.423 |
| w14 | 36 | 0.023156 | 42.81 |
| w15 | 26 | 0.080716 | 7.329 |
| w16 | 26 | -0.052922 | 10.261 |
| w17 | 23 | 0.098761 | 16.899 |
| w18 | 34 | 0.066263 | 11.682 |
| w19 | 22 | -0.019528 | -9.327 |
| w20 | 26 | -0.051218 | -16.183 |
| w21 | 22 | -0.104435 | -17.155 |
| w22 | 34 | -0.003408 | 3.993 |
| w23 | 19 | -0.022641 | -14.604 |
| w24 | 40 | -0.038954 | 13.956 |
| w25 | 23 | 0.18713 | 19.294 |
| w26 | 25 | 0.089151 | -5.196 |
| w27 | 16 | 0.234629 | 68.104 |
| w28 | 26 | 0.056419 | 2.974 |
| w29 | 33 | 0.058144 | 5.913 |
| w30 | 26 | 0.158036 | 8.046 |
| w31 | 38 | 0.016174 | -2.394 |
| w32 | 40 | -0.103954 | -28.323 |

