# Backtest of 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b2_heavy-low-close-next-day-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: XLM as XLMUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- XLMUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5 (a hole of 9 days); w6 (a hole of 122 days); w7 (a hole of 46 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 7 | 0.008955 | -1.666 |
| w9 | 12 | -0.002318 | -6.0 |
| w10 | 9 | 0.012291 | -0.828 |
| w11 | 12 | 0.074457 | 6.246 |
| w12 | 13 | 0.131558 | 16.093 |
| w13 | 15 | 0.21461 | 23.264 |
| w14 | 14 | 0.10137 | 8.805 |
| w15 | 12 | 0.198913 | 20.744 |
| w16 | 13 | 0.09287 | 6.989 |
| w17 | 9 | 0.188038 | 13.951 |
| w18 | 15 | -0.074174 | -11.118 |
| w19 | 3 | 0.118174 | 2.113 |
| w20 | 9 | 0.094506 | 2.105 |
| w21 | 10 | 0.1236 | 2.198 |
| w22 | 10 | -0.051604 | -5.808 |
| w23 | 8 | -0.068229 | -1.251 |
| w24 | 5 | -0.123994 | -9.033 |
| w25 | 12 | -0.007118 | -6.02 |
| w26 | 10 | 0.019668 | -1.306 |
| w27 | 15 | 0.150535 | 30.554 |
| w28 | 9 | -0.004221 | -2.934 |
| w29 | 11 | 0.235864 | 24.399 |
| w30 | 7 | 0.09595 | 1.463 |
| w31 | 7 | 0.142775 | 5.664 |
| w32 | 15 | 0.008068 | 3.388 |

