# Backtest of 087-01_agitated-rise-scaled-burst-continues_1d

- Plan: `../../../../03_test_plan/replay_night10_riseagilong_run/plans/087-01_agitated-rise-scaled-burst-continues_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: LTC, ETH, XMR, INJ, GRT, DOGE, XRP, TRX as LTCUSD, ETHUSD, XMRUSD, INJUSD, GRTUSD, DOGEUSD, XRPUSD, TRXUSD; 1d bars; windows research_2016, data use 2
- Regime method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
- Venue: Kraken spot prices as a proxy for Kraken futures; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- LTCUSD: 30 of 32 windows run. 2 left out by the data use (common/data_use.md, section 3): w1, w2 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w3 | 0 | None | 0.0 |
| w4 | 2 | 0.023793 | 2.456 |
| w5 | 10 | -0.100087 | -1.099 |
| w6 | 6 | -0.077214 | -17.627 |
| w7 | 4 | 0.102328 | 3.195 |
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 1 | 0.116836 | 11.236 |
| w11 | 2 | 0.130308 | 2.372 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 13 | 0.059766 | 51.879 |
| w16 | 16 | -0.156336 | 2.616 |
| w17 | 1 | -0.019293 | -1.882 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 3 | -0.060587 | 1.104 |
| w27 | 0 | None | 0.0 |
| w28 | 7 | 0.008391 | -12.614 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- ETHUSD: 25 of 32 windows run. 7 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w8 | 0 | None | 0.0 |
| w9 | 0 | None | 0.0 |
| w10 | 0 | None | 0.0 |
| w11 | 0 | None | 0.0 |
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 4 | -0.019473 | 2.0 |
| w15 | 4 | 0.019023 | 8.255 |
| w16 | 13 | -0.050863 | 3.087 |
| w17 | 8 | -0.082834 | -2.284 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 18 | 0.053932 | 49.942 |
| w26 | 3 | 0.058518 | 23.827 |
| w27 | 0 | None | 0.0 |
| w28 | 5 | -0.086416 | -16.393 |
| w29 | 1 | -0.042644 | 4.33 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XMRUSD: 21 of 32 windows run. 11 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4 (the coin's first 90 days); w5, w6, w7, w8, w9, w10, w11 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w12 | 0 | None | 0.0 |
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 6 | -0.113995 | -1.222 |
| w16 | 12 | -0.064886 | 30.681 |
| w17 | 2 | -0.010965 | -2.51 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w20 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 4 | 0.023302 | 0.416 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.104031 | -11.223 |
| w29 | 3 | -0.144415 | -3.877 |
| w30 | 9 | -0.125863 | 3.282 |
| w31 | 1 | 0.319811 | 46.185 |
| w32 | 2 | -0.022986 | 4.124 |

- INJUSD: 7 of 32 windows run. 25 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18 (the coin's first 90 days); w19, w20, w21, w22, w23, w24, w25 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 0 | None | 0.0 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- GRTUSD: 9 of 32 windows run. 23 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 (the coin's first 90 days); w17, w18, w19, w20, w21, w22, w23 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w24 | 3 | -0.073625 | -8.017 |
| w25 | 12 | 0.119184 | 39.816 |
| w26 | 6 | -0.033174 | 0.675 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | -0.060863 | -9.042 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- DOGEUSD: 12 of 32 windows run. 20 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13 (the coin's first 90 days); w14, w15, w16, w17, w18, w19, w20 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w21 | 0 | None | 0.0 |
| w22 | 2 | -0.055963 | -3.883 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 3 | 0.006792 | 5.67 |
| w26 | 4 | -0.113888 | -7.45 |
| w27 | 0 | None | 0.0 |
| w28 | 3 | 0.051799 | 3.339 |
| w29 | 0 | None | 0.0 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- XRPUSD: 19 of 32 windows run. 13 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5 (the coin's first 90 days); w6, w7, w8, w9, w10, w11, w12 (the coin's history is shorter than the plan's warm-up: 950 days asked); w20 (a hole of 2 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w13 | 0 | None | 0.0 |
| w14 | 0 | None | 0.0 |
| w15 | 0 | None | 0.0 |
| w16 | 8 | 0.152655 | 61.519 |
| w17 | 1 | -0.070972 | -5.406 |
| w18 | 0 | None | 0.0 |
| w19 | 0 | None | 0.0 |
| w21 | 0 | None | 0.0 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 0 | None | 0.0 |
| w28 | 8 | -0.082481 | -1.465 |
| w29 | 4 | -0.049845 | -5.931 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |

- TRXUSD: 11 of 32 windows run. 21 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days); w15, w16, w17, w18, w19, w20, w21 (the coin's history is shorter than the plan's warm-up: 950 days asked).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w22 | 2 | -0.045366 | -1.653 |
| w23 | 1 | 0.002784 | -0.18 |
| w24 | 0 | None | 0.0 |
| w25 | 0 | None | 0.0 |
| w26 | 0 | None | 0.0 |
| w27 | 14 | 0.099564 | 44.064 |
| w28 | 9 | -0.056525 | -1.417 |
| w29 | 2 | -0.005528 | 6.885 |
| w30 | 0 | None | 0.0 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | None | 0.0 |


## The regime (common/regime.md, A regime's measures)

16313 coin-days, 534 in a position. Periods are cut at the windows' edges.

**Trend**: false changes 38 of 256 changes (15 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising | 36.8 % | 122 | 35.0 | 49.2 | 533 | 0.589 % |
| choppy | 24.6 % | 156 | 21.0 | 25.7 | 1 | 0.438 % |
| falling | 38.6 % | 112 | 48.5 | 56.2 | 0 | - |
| unknown | 0.0 % | 0 | - | - | 0 | - |

**Agitation**: false changes 21 of 243 changes (9 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| calm | 46.0 % | 122 | 64.5 | 61.6 | 0 | - |
| agitated | 35.3 % | 114 | 41.0 | 50.5 | 528 | 0.563 % |
| unknown | 18.6 % | 141 | 19.0 | 21.6 | 6 | 2.865 % |

**Regime**: false changes 49 of 451 changes (11 %).

| state | share of coin-days | periods | median days | mean days | days in a position | mean return a day |
|---|---|---|---|---|---|---|
| rising calm | 13.1 % | 76 | 19.0 | 28.2 | 0 | - |
| rising agitated | 17.0 % | 73 | 28.0 | 37.9 | 527 | 0.563 % |
| choppy calm | 11.8 % | 94 | 19.0 | 20.4 | 0 | - |
| choppy agitated | 7.9 % | 62 | 19.0 | 20.9 | 1 | 0.438 % |
| falling calm | 21.1 % | 82 | 29.5 | 42.0 | 0 | - |
| falling agitated | 10.4 % | 57 | 28.0 | 29.7 | 0 | - |
| unknown | 18.6 % | 141 | 19.0 | 21.6 | 6 | 2.865 % |
