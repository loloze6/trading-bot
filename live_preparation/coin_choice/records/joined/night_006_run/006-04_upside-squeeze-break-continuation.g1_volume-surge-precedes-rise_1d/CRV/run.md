# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 28 | 0.005742 | 17.097 |
| w17 | 27 | 0.015077 | 4.028 |
| w18 | 41 | -0.045402 | 5.026 |
| w19 | 18 | -0.101373 | -13.243 |
| w20 | 30 | -0.133479 | -21.153 |
| w21 | 27 | -0.059593 | -32.108 |
| w22 | 25 | 0.141173 | 20.051 |
| w23 | 18 | 0.059991 | -2.009 |
| w24 | 29 | 0.012246 | 8.337 |
| w25 | 20 | 0.209865 | 28.581 |
| w26 | 29 | 0.000767 | -4.989 |
| w27 | 28 | 0.21837 | 114.817 |
| w28 | 28 | 0.08238 | 11.23 |
| w29 | 25 | 0.047456 | 9.513 |
| w30 | 26 | 0.090029 | 3.921 |
| w31 | 30 | -0.201216 | -34.991 |
| w32 | 25 | -0.077906 | -9.566 |

