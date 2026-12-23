# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound.d1_heavy-volume-bottom-close-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 5 | 0.02754 | -0.131 |
| w9 | 6 | -0.034195 | -5.495 |
| w10 | 6 | -0.00437 | -1.423 |
| w11 | 10 | 0.02527 | 1.27 |
| w12 | 9 | 0.131154 | 3.897 |
| w13 | 9 | 0.292261 | 14.954 |
| w14 | 11 | 0.058156 | 2.042 |
| w15 | 9 | 0.1257 | 8.712 |
| w16 | 6 | 0.037597 | 2.216 |
| w17 | 5 | 0.121636 | 5.777 |
| w18 | 9 | -0.0556 | -6.622 |
| w19 | 0 | 0.084449 | 0.0 |
| w20 | 7 | 0.128358 | 6.017 |
| w21 | 8 | 0.257157 | 12.929 |
| w22 | 5 | -0.079518 | -8.482 |
| w23 | 6 | -0.027863 | 1.748 |
| w24 | 3 | -0.127142 | -6.132 |
| w25 | 10 | 0.082932 | 4.88 |
| w26 | 2 | -0.048477 | -0.862 |
| w27 | 11 | 0.115307 | 13.926 |
| w28 | 3 | 0.02105 | -0.175 |
| w29 | 6 | 0.127566 | 4.094 |
| w30 | 2 | 0.119083 | 0.772 |
| w31 | 6 | 0.26044 | 7.766 |
| w32 | 8 | -0.025314 | -1.621 |

