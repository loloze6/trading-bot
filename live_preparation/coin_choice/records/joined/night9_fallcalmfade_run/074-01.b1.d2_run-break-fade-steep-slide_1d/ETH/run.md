# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 0 | None | 0.0 |
| w2 | 3 | -0.115816 | -3.817 |
| w3 | 8 | 0.029372 | 6.894 |
| w4 | 1 | -0.003206 | -0.393 |
| w5 | 0 | 0.051909 | 0.0 |
| w6 | 2 | 0.049308 | 0.585 |
| w7 | 5 | -0.016568 | -2.136 |
| w8 | 9 | 0.188983 | 21.96 |
| w9 | 19 | 0.21109 | 42.04 |
| w10 | 2 | 0.14896 | 1.118 |
| w11 | 7 | 0.0224 | 0.47 |
| w12 | 10 | 0.052721 | 4.234 |
| w13 | 6 | -0.004632 | 0.357 |
| w14 | 0 | None | 0.0 |
| w15 | 3 | -0.072013 | -2.106 |
| w16 | 0 | None | 0.0 |
| w17 | 5 | 0.018891 | 0.172 |
| w18 | 1 | 0.020562 | 0.538 |
| w19 | 7 | 0.034098 | 2.254 |
| w20 | 8 | 0.022909 | 2.444 |
| w21 | 11 | -0.073946 | -4.093 |
| w22 | 1 | -0.025358 | -0.192 |
| w23 | 2 | -0.071303 | -3.124 |
| w24 | 6 | 0.004963 | -3.217 |
| w25 | 0 | None | 0.0 |
| w26 | 6 | 0.057507 | 4.894 |
| w27 | 3 | 0.006852 | -0.376 |
| w28 | 12 | 0.187431 | 20.23 |
| w29 | 0 | 0.023507 | 0.0 |
| w30 | 11 | 0.03151 | 3.519 |
| w31 | 10 | 0.002227 | 1.398 |
| w32 | 6 | -0.01716 | -2.301 |

