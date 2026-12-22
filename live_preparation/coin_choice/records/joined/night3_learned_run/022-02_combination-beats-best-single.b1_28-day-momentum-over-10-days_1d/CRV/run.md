# Backtest of 022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night3_learned_run/plans/022-02_combination-beats-best-single.b1_28-day-momentum-over-10-days_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: CRV as CRVUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- CRVUSD: 17 of 32 windows run. 15 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w16 | 22 | 0.030436 | 47.815 |
| w17 | 43 | -0.123571 | -29.153 |
| w18 | 31 | -0.191971 | 11.93 |
| w19 | 44 | -0.08866 | -31.097 |
| w20 | 41 | 0.027333 | 22.045 |
| w21 | 42 | -0.242744 | -12.166 |
| w22 | 24 | 0.024626 | 8.891 |
| w23 | 43 | -0.051943 | 14.912 |
| w24 | 38 | -0.106306 | -20.34 |
| w25 | 35 | 0.109271 | 32.413 |
| w26 | 45 | -0.109039 | -34.066 |
| w27 | 41 | 0.130964 | 116.35 |
| w28 | 36 | 0.009525 | 12.235 |
| w29 | 45 | 0.045953 | -24.868 |
| w30 | 36 | -0.099687 | 7.341 |
| w31 | 41 | 0.019375 | 0.941 |
| w32 | 42 | 0.030563 | -1.899 |

