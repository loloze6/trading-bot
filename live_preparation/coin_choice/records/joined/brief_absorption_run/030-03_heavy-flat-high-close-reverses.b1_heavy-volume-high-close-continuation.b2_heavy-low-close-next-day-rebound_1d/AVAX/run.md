# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: AVAX as AVAXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- AVAXUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 10 | 0.045885 | 1.353 |
| w21 | 8 | 0.05522 | -3.783 |
| w22 | 13 | -0.064224 | -2.252 |
| w23 | 9 | -0.168856 | -17.543 |
| w24 | 22 | 0.00037 | 12.157 |
| w25 | 11 | 0.144994 | 12.947 |
| w26 | 12 | -0.013284 | -3.151 |
| w27 | 9 | 0.009463 | 2.503 |
| w28 | 9 | 0.110344 | 6.644 |
| w29 | 10 | 0.029932 | 2.159 |
| w30 | 14 | 0.055589 | 0.698 |
| w31 | 9 | 0.198425 | 11.026 |
| w32 | 15 | -0.071851 | -13.585 |

