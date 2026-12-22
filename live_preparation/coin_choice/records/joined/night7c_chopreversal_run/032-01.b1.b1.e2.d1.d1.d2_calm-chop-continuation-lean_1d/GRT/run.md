# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: GRT as GRTUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- GRTUSD: 15 of 32 windows run. 17 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w18 | 41 | -0.097538 | -4.019 |
| w19 | 32 | 0.006966 | -0.345 |
| w20 | 26 | -0.015083 | -16.446 |
| w21 | 35 | -0.026402 | -4.59 |
| w22 | 23 | -0.000839 | -11.242 |
| w23 | 33 | -0.060048 | -5.126 |
| w24 | 33 | -0.004386 | 20.585 |
| w25 | 18 | 0.026684 | 12.859 |
| w26 | 33 | 0.090811 | 15.955 |
| w27 | 41 | -0.076892 | -13.69 |
| w28 | 37 | -0.059892 | -0.952 |
| w29 | 33 | -0.046393 | -0.915 |
| w30 | 33 | -0.010061 | 5.866 |
| w31 | 35 | -0.147446 | -3.665 |
| w32 | 30 | 0.059167 | -8.12 |

