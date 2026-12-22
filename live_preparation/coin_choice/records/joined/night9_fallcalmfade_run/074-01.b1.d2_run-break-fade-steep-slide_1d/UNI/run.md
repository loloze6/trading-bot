# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: UNI as UNIUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- UNIUSD: 16 of 32 windows run. 16 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w17 | 7 | 0.169128 | 5.182 |
| w18 | 6 | 0.001208 | 0.291 |
| w19 | 12 | 0.017589 | 3.001 |
| w20 | 8 | 0.10096 | 11.324 |
| w21 | 13 | -0.120944 | -8.145 |
| w22 | 3 | 0.082858 | 3.221 |
| w23 | 7 | 0.049726 | 4.411 |
| w24 | 7 | 0.017735 | -2.567 |
| w25 | 1 | 0.041365 | 0.832 |
| w26 | 14 | -0.013847 | -2.298 |
| w27 | 2 | 0.03043 | 0.139 |
| w28 | 14 | 0.198915 | 21.278 |
| w29 | 2 | 0.064997 | 1.256 |
| w30 | 15 | -0.113938 | -13.255 |
| w31 | 16 | 0.057212 | 6.755 |
| w32 | 5 | -0.071069 | -9.028 |

