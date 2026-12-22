# Backtest of 031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1.d2_uptrend-thursday-weekend-momentum_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ADA as ADAUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ADAUSD: 23 of 32 windows run. 9 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w10 | 13 | 0.233431 | 45.382 |
| w11 | 7 | -0.039578 | -3.288 |
| w12 | 0 | None | 0.0 |
| w13 | 8 | -0.007726 | -5.527 |
| w14 | 14 | -0.128428 | 11.488 |
| w15 | 10 | -0.037139 | 24.29 |
| w16 | 18 | 0.03522 | 38.69 |
| w17 | 11 | 0.148682 | 28.773 |
| w18 | 2 | 0.020457 | -1.29 |
| w19 | 3 | 0.008641 | 3.811 |
| w20 | 5 | 0.008744 | 0.301 |
| w21 | 2 | 0.142657 | 1.158 |
| w22 | 9 | 0.144618 | 15.133 |
| w23 | 0 | None | 0.0 |
| w24 | 10 | 0.084615 | 34.563 |
| w25 | 6 | -0.030891 | -4.402 |
| w26 | 0 | None | 0.0 |
| w27 | 10 | 0.488851 | 96.896 |
| w28 | 4 | 0.113464 | 0.833 |
| w29 | 12 | 0.019217 | 2.153 |
| w30 | 4 | -0.275862 | -9.306 |
| w31 | 0 | None | 0.0 |
| w32 | 7 | -0.06887 | -11.166 |

