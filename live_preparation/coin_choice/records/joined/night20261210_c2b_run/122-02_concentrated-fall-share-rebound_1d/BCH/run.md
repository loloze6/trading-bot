# Backtest of 122-02_concentrated-fall-share-rebound_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night20261210_c2b_run/plans/122-02_concentrated-fall-share-rebound_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days); w7, w8, w9 (the coin's history is shorter than the plan's warm-up: 475 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 28 | 0.011273 | 9.618 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 12 | 0.05273 | 4.547 |
| w14 | 22 | 0.067838 | -0.842 |
| w15 | 0 | None | 0.0 |
| w16 | 0 | None | 0.0 |
| w17 | 11 | 0.023664 | 8.162 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 36 | 0.107543 | -11.388 |
| w21 | 29 | 0.011672 | 1.917 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | 0.006224 | -0.956 |
| w27 | 14 | -0.067239 | 3.48 |
| w28 | 20 | 0.117509 | 12.378 |
| w29 | 8 | 0.106959 | 15.266 |
| w30 | 0 | None | 0.0 |
| w31 | 20 | 0.097079 | 9.045 |
| w32 | 26 | 0.034235 | -15.713 |

