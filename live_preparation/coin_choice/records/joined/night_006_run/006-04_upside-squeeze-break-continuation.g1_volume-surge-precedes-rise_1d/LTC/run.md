# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC as LTCUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 18 | 0.043243 | 7.522 |
| w2 | 25 | -0.138395 | -16.346 |
| w3 | 23 | -0.022568 | -0.519 |
| w4 | 39 | -0.029379 | 26.26 |
| w5 | 36 | 0.025294 | 24.92 |
| w6 | 25 | 0.111703 | 35.098 |
| w7 | 23 | 0.085788 | 6.088 |
| w8 | 25 | -0.013978 | -14.379 |
| w9 | 35 | -0.080824 | -33.389 |
| w10 | 18 | -0.08941 | -3.39 |
| w11 | 34 | 0.015515 | -0.105 |
| w12 | 21 | 0.022913 | -6.212 |
| w13 | 23 | 0.083583 | 24.797 |
| w14 | 23 | 0.036231 | 17.127 |
| w15 | 35 | 0.0218 | 17.88 |
| w16 | 30 | -0.070061 | 0.624 |
| w17 | 20 | 0.111806 | 10.433 |
| w18 | 18 | -0.101395 | -21.513 |
| w19 | 24 | 0.002102 | -6.005 |
| w20 | 27 | 0.021545 | -12.604 |
| w21 | 21 | -0.007692 | -1.312 |
| w22 | 29 | 0.117302 | 21.858 |
| w23 | 28 | -0.002526 | -4.193 |
| w24 | 38 | -0.009546 | 4.085 |
| w25 | 27 | 0.026886 | 9.274 |
| w26 | 22 | 0.14103 | 13.167 |
| w27 | 26 | 0.009867 | 25.221 |
| w28 | 31 | -0.169731 | -17.276 |
| w29 | 29 | 0.101753 | 25.51 |
| w30 | 23 | -0.105188 | -20.074 |
| w31 | 19 | -0.146899 | -22.401 |
| w32 | 26 | 0.058467 | 3.269 |

