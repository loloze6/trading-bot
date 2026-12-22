# Backtest of 034-01.d1_wide-range-low-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7_steadydecline_run/plans/034-01.d1_wide-range-low-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16 (the coin's history is shorter than the plan's warm-up: 395 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 60 | 0.142117 | 10.35 |
| w18 | 21 | -0.029985 | -4.873 |
| w19 | 8 | -0.075262 | -8.552 |
| w20 | 52 | 0.170816 | 23.83 |
| w21 | 13 | 0.11216 | 5.901 |
| w22 | 57 | 0.045828 | 8.974 |
| w23 | 26 | -0.124327 | -14.661 |
| w24 | 32 | -0.012872 | 3.007 |
| w25 | 56 | 0.114178 | 19.338 |
| w26 | 30 | 0.063464 | 12.296 |
| w27 | 41 | -0.140185 | -16.408 |
| w28 | 71 | 0.00523 | -0.771 |
| w29 | 3 | 0.102574 | 5.408 |
| w30 | 18 | 0.287821 | 18.664 |
| w31 | 12 | 0.08835 | 3.685 |
| w32 | 17 | -0.065709 | -5.995 |

