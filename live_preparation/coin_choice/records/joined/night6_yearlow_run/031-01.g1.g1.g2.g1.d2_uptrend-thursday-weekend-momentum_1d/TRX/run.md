# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 7 | -0.159861 | -19.466 |
| w16 | 14 | 0.022359 | 27.257 |
| w17 | 5 | 0.071253 | 6.087 |
| w18 | 9 | -0.125132 | -2.392 |
| w19 | 4 | -0.05985 | -4.931 |
| w20 | 6 | 0.045686 | 1.269 |
| w21 | 2 | 0.003937 | 1.371 |
| w22 | 14 | 0.094822 | 13.427 |
| w23 | 18 | 0.233027 | 31.549 |
| w24 | 19 | 0.05358 | 18.641 |
| w25 | 10 | 0.083645 | 8.908 |
| w26 | 16 | 0.06675 | 15.122 |
| w27 | 11 | 0.024924 | 29.361 |
| w28 | 10 | -0.129993 | -3.654 |
| w29 | 18 | -0.000541 | 0.078 |
| w30 | 1 | -0.102211 | -1.013 |
| w31 | 15 | -0.093191 | 3.767 |
| w32 | 9 | 0.054366 | 1.759 |

