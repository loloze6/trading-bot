# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 3 | 0.217945 | -10.283 |
| w16 | 5 | 0.129619 | 22.293 |
| w17 | 3 | 0.012403 | 0.949 |
| w18 | 2 | -0.096592 | -1.068 |
| w19 | 3 | 0.10686 | -15.933 |
| w20 | 4 | 0.003402 | -0.84 |
| w21 | 2 | -0.045209 | -0.518 |
| w22 | 2 | -0.101983 | -7.12 |
| w23 | 3 | -0.049745 | -25.448 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.05315 | 22.975 |
| w26 | 2 | 0.202024 | -1.388 |
| w27 | 2 | 0.001577 | 0.859 |
| w28 | 0 | None | 0.0 |
| w29 | 2 | 0.058374 | -2.422 |
| w30 | 2 | 0.023972 | 3.469 |
| w31 | 4 | 0.092603 | 3.078 |
| w32 | 2 | 0.006504 | -6.872 |

