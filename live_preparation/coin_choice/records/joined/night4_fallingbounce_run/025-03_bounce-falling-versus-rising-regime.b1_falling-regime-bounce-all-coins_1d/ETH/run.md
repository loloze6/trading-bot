# Backtest of 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 34 | -0.05611 | 101.127 |
| w2 | 30 | -0.003423 | -4.256 |
| w3 | 27 | -0.203293 | 21.021 |
| w4 | 29 | 0.180115 | 234.148 |
| w5 | 30 | 0.065002 | 86.741 |
| w6 | 31 | 0.204563 | 89.132 |
| w7 | 31 | 0.024671 | -18.241 |
| w8 | 26 | 0.055817 | 17.84 |
| w9 | 25 | -0.004304 | -5.281 |
| w10 | 27 | -0.144211 | -5.329 |
| w11 | 33 | -0.029451 | 29.239 |
| w12 | 27 | 0.033248 | 11.365 |
| w13 | 26 | -0.011381 | -22.045 |
| w14 | 33 | -0.025234 | 53.828 |
| w15 | 39 | 0.059424 | 5.328 |
| w16 | 35 | 0.051216 | 88.948 |
| w17 | 36 | -0.095343 | -33.706 |
| w18 | 27 | -0.009869 | 20.423 |
| w19 | 26 | -0.050505 | -3.102 |
| w20 | 27 | -0.063906 | -46.084 |
| w21 | 30 | -0.011274 | 17.665 |
| w22 | 38 | 0.147258 | 26.488 |
| w23 | 20 | -0.022221 | -14.565 |
| w24 | 29 | -0.10964 | -20.813 |
| w25 | 30 | -0.019766 | 30.211 |
| w26 | 27 | 0.040598 | 27.906 |
| w27 | 38 | 0.04402 | 47.291 |
| w28 | 22 | 0.19372 | 25.098 |
| w29 | 38 | 0.025396 | 39.509 |
| w30 | 24 | -0.009971 | -6.997 |
| w31 | 30 | 0.024141 | 48.986 |
| w32 | 28 | -0.033651 | -56.25 |

