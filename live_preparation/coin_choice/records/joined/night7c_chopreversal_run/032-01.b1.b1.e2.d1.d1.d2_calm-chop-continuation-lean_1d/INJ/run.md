# Backtest of 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: INJ as INJUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- INJUSD: 13 of 32 windows run. 19 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19 (the coin's history is shorter than the plan's warm-up: 182 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w20 | 25 | 0.033326 | 4.406 |
| w21 | 36 | -0.157656 | -14.952 |
| w22 | 27 | -0.016894 | 9.791 |
| w23 | 38 | -0.123156 | -33.662 |
| w24 | 24 | 0.025408 | 91.693 |
| w25 | 33 | -0.155738 | -43.555 |
| w26 | 34 | -0.05224 | -32.968 |
| w27 | 52 | -0.092601 | -49.129 |
| w28 | 43 | -0.106662 | 9.67 |
| w29 | 33 | -0.047994 | -11.566 |
| w30 | 32 | 0.048181 | -13.088 |
| w31 | 31 | -0.056331 | 35.927 |
| w32 | 24 | -0.103956 | -33.029 |

