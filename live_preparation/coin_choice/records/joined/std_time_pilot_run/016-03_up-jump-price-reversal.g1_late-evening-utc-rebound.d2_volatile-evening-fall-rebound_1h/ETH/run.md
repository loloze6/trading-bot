# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ETH as ETHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ETHUSD: 31 of 32 windows run. 1 left out by the data use (common/data_use.md, section 3): w1 (the coin's 1h history is shorter than the plan's warm-up: 2400 bars asked, 768 before the window).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w2 | 44 | 0.005172 | 3.327 |
| w3 | 54 | -0.019936 | 5.684 |
| w4 | 27 | -0.055184 | 15.607 |
| w5 | 32 | -0.000308 | 17.136 |
| w6 | 52 | 0.046011 | 15.33 |
| w7 | 30 | 0.03646 | -8.575 |
| w8 | 39 | -0.042572 | -9.221 |
| w9 | 70 | -0.025445 | -11.314 |
| w10 | 30 | 0.020182 | 15.078 |
| w11 | 44 | 0.037566 | 10.376 |
| w12 | 55 | 0.014213 | 15.213 |
| w13 | 56 | -0.034191 | 1.815 |
| w14 | 15 | -0.004314 | 10.841 |
| w15 | 42 | 0.069461 | 2.959 |
| w16 | 36 | 0.039498 | 21.404 |
| w17 | 29 | -0.002606 | 28.968 |
| w18 | 53 | -0.019195 | 4.681 |
| w19 | 36 | 0.046208 | 6.547 |
| w20 | 53 | 0.001066 | 7.247 |
| w21 | 45 | -0.030834 | -8.913 |
| w22 | 43 | -0.007702 | 35.398 |
| w23 | 35 | -0.029014 | 19.192 |
| w24 | 48 | 0.014396 | 18.692 |
| w25 | 46 | 0.013238 | 36.398 |
| w26 | 29 | 0.02527 | -22.644 |
| w27 | 44 | -0.014416 | 19.972 |
| w28 | 54 | 0.030353 | 20.133 |
| w29 | 58 | 0.019903 | 32.559 |
| w30 | 49 | -0.033263 | 1.325 |
| w31 | 31 | 0.000137 | -9.116 |
| w32 | 48 | 0.014026 | -18.321 |

