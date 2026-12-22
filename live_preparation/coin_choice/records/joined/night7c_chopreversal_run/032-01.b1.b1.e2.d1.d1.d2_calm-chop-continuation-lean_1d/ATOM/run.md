# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days); w12 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 38 | 0.052885 | 0.239 |
| w14 | 24 | 0.100211 | 70.177 |
| w15 | 40 | -0.109905 | -35.835 |
| w16 | 33 | -0.132811 | 14.988 |
| w17 | 26 | -0.057976 | 1.429 |
| w18 | 24 | -0.092808 | 0.104 |
| w19 | 31 | -0.006594 | -20.055 |
| w20 | 28 | 0.050538 | -5.23 |
| w21 | 34 | -0.008684 | 1.199 |
| w22 | 28 | 0.03856 | -8.982 |
| w23 | 25 | -0.016805 | 18.38 |
| w24 | 29 | -0.036701 | 20.705 |
| w25 | 31 | -0.006029 | 9.891 |
| w26 | 32 | 0.031856 | 21.751 |
| w27 | 45 | 0.034039 | -24.045 |
| w28 | 39 | -0.183582 | -21.924 |
| w29 | 43 | -0.079091 | -50.677 |
| w30 | 32 | 0.110811 | 29.215 |
| w31 | 32 | 0.151144 | 4.499 |
| w32 | 25 | -0.0064 | -13.778 |

