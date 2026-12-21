# Why v8 earned nothing from 2025 to August 2026 (2026-12-21): what was already known, joined

**Read this before opening the question again** (the operator, 2026-12-21: "you are turning in circle"). No portfolio
is built or judged here.

| When | Finding | File |
|---|---|---|
| 2026-11-29 | in 2022, 2025, 2026 the long strategies stop earning: coins named "rising" fall | `WEAK_YEARS_RUN.md` (v6) |
| 2026-12-09 | since 2022, when the market reads "rising", it goes on to fall; a market regime does not hold the loss | `MARKET_REGIME_CHECK_RUN.md` |
| 2026-12-16 | the reasoning layer's why on v8: it is long when the market falls | `../reasoning/why/v8coins_run/` (2016-2021) |

**By strategy** (`why_v8_stopped_earning/v8_by_strategy.py`: the live file's size and weights, after measured costs,
the live coins), points a year:
| | 2016-21 | 2022 | 2023-24 | 2025 to Aug 2026 |
|---|---|---|---|---|
| 001-01.a1.c1, 018-05.b1, 031-01.g1.g1.g2.g1.d1 (long, in rising markets) | +24.4 | -6.9 | +31.9 | -2.7 |
| the 12 others | +28.8 | +13.2 | +26.1 | +3.8 |

Three strategies made 55 % of 2023-24 and lost a little since; they also lost in 2022 and came back, and each earned
on 2026-09-01 to 12-19 (`A1221_FILL_AND_FRESH_DATES_RUN.md`'s records). It reads as a market whose rises stopped
carrying on, more than as dead strategies.

**The layer's strategies are in the portfolio by the standard way:** its run's strategies are candidates like any
other; step 10 (`../orchestration/combine/helper/update.py`, the rules in force) took one,
134-01.g1.g1.g1.b1.b1.d1, in v25 to v27 (4.8 % of v27's weight). Checked 2026-12-21: 290 candidates, the same as v27's:
no new version.

**Withdrawn:** a trial of the same evening (that strategy added to v8 with v8's weight rule; commit `f2634a46b8b`). It
went around step 10; the operator refused it. A portfolio is built by step 10 only; no figure of that trial is used.
