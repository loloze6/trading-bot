# Backtest of 032-02.b1.e2_tight-range-breakouts-continue_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night7c_rangefail_run/plans/032-02.b1.e2_tight-range-breakouts-continue_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 32 of 32 windows run.

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w1 | 3 | -0.086384 | 29.692 |
| w2 | 4 | 0.080029 | -5.146 |
| w3 | 0 | None | 0.0 |
| w4 | 1 | -0.045997 | -0.305 |
| w5 | 1 | -0.006012 | 2.152 |
| w6 | 6 | 0.223975 | 30.467 |
| w7 | 0 | None | 0.0 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | -0.059213 | -0.825 |
| w11 | 4 | 0.171575 | 11.153 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | 0.004918 | 0.0 |
| w14 | 4 | 0.03813 | 29.929 |
| w15 | 6 | 0.058057 | 12.6 |
| w16 | 10 | 0.081003 | 16.108 |
| w17 | 5 | 0.006734 | 31.181 |
| w18 | 3 | -0.08653 | -3.22 |
| w19 | 2 | 0.062859 | -1.091 |
| w20 | 0 | 0.001287 | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 8 | 0.049614 | 3.014 |
| w23 | 1 | -0.147388 | -1.613 |
| w24 | 5 | 0.005169 | 3.484 |
| w25 | 6 | 0.084839 | 11.366 |
| w26 | 2 | -0.032547 | -0.16 |
| w27 | 4 | 0.098538 | 4.225 |
| w28 | 0 | None | 0.0 |
| w29 | 5 | 0.094579 | 26.77 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 2 | 0.006836 | 2.133 |

