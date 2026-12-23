# Backtest of 031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d1_thursday-rise-into-weekend_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 17 | -0.002368 | 27.877 |
| w2 | 10 | -0.166335 | -31.896 |
| w3 | 7 | 0.037881 | -2.888 |
| w4 | 22 | 0.049617 | 6.783 |
| w5 | 17 | -0.071445 | 3.593 |
| w6 | 13 | -0.016247 | 16.68 |
| w7 | 11 | 0.083231 | 20.091 |
| w8 | 7 | 0.024313 | 1.753 |
| w9 | 7 | 0.149296 | 9.814 |
| w10 | 15 | 0.099676 | 10.444 |
| w11 | 11 | -0.014132 | 7.008 |
| w12 | 8 | -0.099773 | -6.85 |
| w13 | 16 | 0.040944 | 10.652 |
| w14 | 14 | -0.026168 | 42.131 |
| w15 | 15 | -0.032976 | 14.743 |
| w16 | 20 | -0.061317 | 1.387 |
| w17 | 13 | 0.13325 | 30.416 |
| w18 | 12 | -0.03095 | -3.448 |
| w19 | 6 | -0.034913 | -2.332 |
| w20 | 8 | -0.049643 | -3.106 |
| w21 | 5 | 0.160656 | 13.244 |
| w22 | 17 | 0.101367 | 18.999 |
| w23 | 9 | 0.084903 | -0.999 |
| w24 | 16 | -0.091338 | -4.189 |
| w25 | 13 | -0.052587 | -4.528 |
| w26 | 8 | 0.010957 | 3.0 |
| w27 | 16 | 0.078585 | 23.972 |
| w28 | 5 | -0.026064 | -1.254 |
| w29 | 17 | -0.01459 | 11.721 |
| w30 | 4 | -0.354377 | -15.308 |
| w31 | 14 | 0.058108 | 0.741 |
| w32 | 8 | 0.101684 | 3.405 |

