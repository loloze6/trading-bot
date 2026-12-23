# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LINK as LINKUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LINKUSD: 20 of 32 windows run. 12 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 6 | -0.019143 | 20.462 |
| w14 | 8 | 0.258934 | 81.872 |
| w15 | 4 | 0.009388 | -5.208 |
| w16 | 5 | -0.015663 | 8.647 |
| w17 | 4 | -0.051965 | -0.358 |
| w18 | 3 | -0.152369 | -2.699 |
| w19 | 2 | 0.044305 | 0.07 |
| w20 | 2 | 0.109039 | -18.663 |
| w21 | 0 | None | 0.0 |
| w22 | 10 | -0.005943 | -15.721 |
| w23 | 2 | 0.219691 | 15.056 |
| w24 | 2 | -0.028434 | -0.923 |
| w25 | 1 | -0.128988 | -3.812 |
| w26 | 1 | -0.059393 | -5.421 |
| w27 | 4 | 0.022317 | 45.167 |
| w28 | 3 | 0.027161 | -4.211 |
| w29 | 5 | -0.140206 | 51.426 |
| w30 | 0 | None | 0.0 |
| w31 | 4 | -0.061086 | -3.712 |
| w32 | 4 | 0.025724 | -9.347 |

