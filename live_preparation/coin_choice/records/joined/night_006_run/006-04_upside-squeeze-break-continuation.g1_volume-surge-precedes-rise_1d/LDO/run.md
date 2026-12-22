# Backtest of 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 30 | 0.079682 | -0.979 |
| w22 | 25 | 0.049483 | 12.225 |
| w23 | 29 | -0.007639 | -3.272 |
| w24 | 27 | 0.00704 | 16.331 |
| w25 | 22 | 0.031852 | 1.239 |
| w26 | 28 | 0.093205 | 5.078 |
| w27 | 22 | 0.002622 | 9.156 |
| w28 | 26 | 0.023063 | -4.211 |
| w29 | 18 | 0.032755 | 10.243 |
| w30 | 25 | 0.00894 | -3.896 |
| w31 | 25 | -0.09188 | -28.323 |
| w32 | 21 | -0.044335 | -4.553 |

