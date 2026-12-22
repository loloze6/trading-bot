# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 6 | -0.039502 | 6.509 |
| w11 | 1 | -0.200224 | -6.443 |
| w12 | 2 | 0.089299 | 2.706 |
| w13 | 7 | 0.010586 | 25.835 |
| w14 | 4 | -0.166911 | 27.326 |
| w15 | 0 | None | 0.0 |
| w16 | 7 | -0.086888 | 17.991 |
| w17 | 7 | -0.073178 | 44.942 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 2 | -0.028531 | -1.218 |
| w21 | 1 | -0.031276 | -1.831 |
| w22 | 4 | -0.074997 | 27.716 |
| w23 | 0 | None | 0.0 |
| w24 | 3 | 0.034513 | 34.081 |
| w25 | 2 | 0.083443 | 12.617 |
| w26 | 0 | None | 0.0 |
| w27 | 7 | 0.149763 | 43.523 |
| w28 | 0 | -0.014896 | 0.0 |
| w29 | 5 | 0.00205 | 15.843 |
| w30 | 2 | 0.101369 | -6.338 |
| w31 | 4 | -0.121775 | -9.951 |
| w32 | 3 | -0.042015 | -12.66 |

