# Backtest of 016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/std_time_pilot_run/plans/016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: ATOM as ATOMUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- ATOMUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 24 | 0.008206 | 5.923 |
| w13 | 42 | -0.013268 | -8.003 |
| w14 | 42 | 0.011644 | 13.888 |
| w15 | 31 | 0.043745 | 12.935 |
| w16 | 68 | 0.007739 | 5.087 |
| w17 | 38 | 0.010314 | 20.765 |
| w18 | 54 | 0.017086 | 6.255 |
| w19 | 34 | 0.01814 | 9.262 |
| w20 | 28 | -0.024703 | -5.425 |
| w21 | 45 | -0.057573 | -11.651 |
| w22 | 41 | 0.044248 | 25.059 |
| w23 | 26 | -0.000951 | -13.521 |
| w24 | 48 | 0.009411 | 2.58 |
| w25 | 40 | -0.038764 | 19.213 |
| w26 | 26 | 0.010056 | 14.145 |
| w27 | 43 | 0.022526 | 7.786 |
| w28 | 45 | 0.025411 | 0.11 |
| w29 | 51 | -0.020343 | -9.636 |
| w30 | 46 | -0.037366 | -13.161 |
| w31 | 32 | -0.023758 | 2.727 |
| w32 | 56 | 0.034327 | 19.305 |

