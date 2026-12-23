# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 9 | -0.155237 | -12.75 |
| w16 | 14 | 0.022359 | 27.257 |
| w17 | 9 | 0.080981 | 12.673 |
| w18 | 12 | -0.099056 | -0.522 |
| w19 | 8 | -0.150129 | -12.796 |
| w20 | 15 | 0.057819 | 2.657 |
| w21 | 9 | -0.033376 | -2.634 |
| w22 | 14 | 0.095823 | 13.427 |
| w23 | 18 | 0.233027 | 31.549 |
| w24 | 20 | 0.055205 | 19.786 |
| w25 | 10 | 0.084084 | 8.908 |
| w26 | 20 | 0.066729 | 14.937 |
| w27 | 13 | 0.02177 | 29.383 |
| w28 | 12 | -0.138182 | -2.471 |
| w29 | 18 | -0.000541 | 0.078 |
| w30 | 3 | -0.193185 | -3.872 |
| w31 | 20 | -0.01733 | 15.75 |
| w32 | 13 | 0.025528 | 0.361 |

