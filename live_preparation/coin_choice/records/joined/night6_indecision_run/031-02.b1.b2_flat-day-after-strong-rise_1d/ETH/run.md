# Backtest of 031-02.b1.b2_flat-day-after-strong-rise_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night6_indecision_run/plans/031-02.b1.b2_flat-day-after-strong-rise_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 5 | -0.088628 | 89.769 |
| w2 | 0 | None | 0.0 |
| w3 | 0 | None | 0.0 |
| w4 | 8 | 0.049206 | 132.053 |
| w5 | 8 | -0.127963 | 10.029 |
| w6 | 2 | -0.033698 | -1.94 |
| w7 | 4 | 0.041084 | 30.427 |
| w8 | 0 | 0.060934 | 0.0 |
| w9 | 2 | -0.184618 | 0.253 |
| w10 | 2 | 0.115786 | 0.596 |
| w11 | 0 | None | 0.0 |
| w12 | 4 | 0.035961 | 6.58 |
| w13 | 6 | 0.038103 | 19.005 |
| w14 | 0 | None | 0.0 |
| w15 | 2 | 0.048405 | 0.648 |
| w16 | 6 | -0.153627 | 6.876 |
| w17 | 2 | 0.074965 | -14.716 |
| w18 | 2 | -0.056454 | 1.023 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 2 | 0.006772 | -0.277 |
| w22 | 4 | 0.047765 | -0.963 |
| w23 | 0 | None | 0.0 |
| w24 | 4 | -0.081009 | 8.178 |
| w25 | 4 | 0.109203 | 20.22 |
| w26 | 4 | -0.032103 | 1.537 |
| w27 | 0 | -0.026724 | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.045625 | 3.208 |
| w30 | 3 | -0.050956 | -8.206 |
| w31 | 0 | None | 0.0 |
| w32 | 1 | -0.088403 | -0.812 |

