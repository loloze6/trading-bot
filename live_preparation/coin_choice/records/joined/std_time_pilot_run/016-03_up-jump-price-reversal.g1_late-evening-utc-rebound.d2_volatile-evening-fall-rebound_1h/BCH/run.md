# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: BCH as BCHUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- BCHUSD: 26 of 32 windows run. 6 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w7 | 19 | 0.016815 | 0.691 |
| w8 | 33 | -0.012925 | -1.292 |
| w9 | 72 | 0.032943 | -23.583 |
| w10 | 24 | 0.005892 | 13.027 |
| w11 | 38 | 0.031359 | 13.535 |
| w12 | 32 | -0.002384 | 7.368 |
| w13 | 48 | -0.006236 | 18.786 |
| w14 | 22 | -0.01371 | 15.766 |
| w15 | 58 | 0.031163 | -9.205 |
| w16 | 41 | 0.017596 | 6.295 |
| w17 | 37 | -0.00073 | 12.441 |
| w18 | 52 | -0.006944 | -19.527 |
| w19 | 38 | 0.045173 | -14.372 |
| w20 | 54 | -0.004181 | -6.655 |
| w21 | 22 | -0.005034 | -8.192 |
| w22 | 45 | 0.01962 | 18.445 |
| w23 | 55 | -0.002429 | 1.623 |
| w24 | 55 | 0.008665 | -3.606 |
| w25 | 56 | 0.032612 | -6.58 |
| w26 | 45 | 0.023548 | 13.885 |
| w27 | 46 | 0.012465 | 13.281 |
| w28 | 47 | 0.006889 | 6.195 |
| w29 | 41 | 0.01504 | 3.592 |
| w30 | 38 | -0.038246 | 2.818 |
| w31 | 24 | -0.016721 | 26.653 |
| w32 | 67 | 0.028318 | -33.87 |

