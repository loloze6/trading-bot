# Backtest of 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LDO as LDOUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LDOUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 6 | 0.032196 | 4.241 |
| w22 | 10 | 0.030118 | 2.081 |
| w23 | 2 | 0.008319 | 2.097 |
| w24 | 6 | 0.000814 | 1.831 |
| w25 | 2 | 0.01774 | -7.219 |
| w26 | 3 | 0.05373 | 7.057 |
| w27 | 6 | -0.002954 | 3.65 |
| w28 | 5 | 0.047387 | -8.611 |
| w29 | 4 | 0.004729 | 5.141 |
| w30 | 6 | -0.009253 | 1.766 |
| w31 | 6 | -0.051167 | -12.327 |
| w32 | 3 | -0.043817 | -8.786 |

