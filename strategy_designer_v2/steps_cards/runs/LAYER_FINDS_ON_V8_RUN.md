# Why v8 stopped earning, and what the reasoning layer's finds add to it (2026-12-21)

**Asked by the operator (2026-12-21):** "And here again we built the reasoning layer that is supposed to answer that."
The question was already answered in parts; this file joins them and measures the one link that was missing. **Read it
before opening the question again.** No expected outcomes were written before the measure (a gap: said here).

## What was already known
| When | Finding | File |
|---|---|---|
| 2026-11-29 | in 2022, 2025, 2026 the long strategies stop earning: coins named "rising" fall | `WEAK_YEARS_RUN.md` (v6) |
| 2026-12-09 | since 2022, when the market reads "rising", it goes on to fall; a market regime does not hold the loss | `MARKET_REGIME_CHECK_RUN.md` |
| 2026-12-16 | the layer's why on v8: it is long when the market falls; the need: a position that gains then | `../reasoning/why/v8coins_run/`, `../reasoning/direction/v8coins_run/` (read on 2016-2021 only) |
| 2026-12-17 | the run on that direction: 25 ideas, 28 USD, 5 real, 3 of them reduce the loss | `NIGHT_20261217_REPORT.md`, session 10 |

**Missing until today:** "whether adding them makes v8 stronger at the accepted fall".

## Measured today: each find added to live v8 (the change judge, `../reasoning/judge/`; `layer_finds_on_v8/changes/`)
Return a year at the accepted fall (40 %, the size aiming at 20 %), after measured costs, on the live coins:
| Added | All years (v8: 44.5 %) | From 2022 (v8: 26.5 %) | Verdict |
|---|---|---|---|
| **134-01.g1.g1.g1.b1.b1.d1** "the sharpest unrecovered fall continues" (short) | **50.9 %** | **30.5 %** | helps |
| its 5 relatives (the same bet) | 48.9 to 49.8 % | 29.1 to 29.7 % | helps |
| 135-02.b1 "two-day rise reversal" | 20.3 % | 15.7 % | does not help |

By year (`layer_finds_on_v8/v8plus.py`; 2026 to August):
| | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| v8 | +65.6 | +2.3 | +63.5 | +78.6 | -0.2 | -0.5 |
| v8 + 134-01...d1 | +74.8 | +4.8 | +72.2 | +85.1 | +0.2 | +2.3 |

Higher in every year from 2016. On the 110 fresh days (`fresh.py`): +6.62 % against +6.56 %: it hardly traded.

## Where the earnings went (points a year, sized as live)
| Strategy | 2022 | 2023-24 | 2025 to Aug 2026 |
|---|---|---|---|
| 001-01.a1.c1 | -3.3 | +13.4 | +0.7 |
| 018-05.b1 | -5.0 | +12.0 | -2.1 |
| 031-01.g1.g1.g2.g1.d1 | +1.2 | +9.3 | -1.6 |
| the 12 others | +12.8 | +28.0 | +4.8 |

Three long strategies made 55 % of 2023-24 and nothing since; they also lost together in 2022 (-7.1) and came back. All
three earned again on the 110 fresh days (`fresh.py`'s records). This reads as a market that stopped offering
continued rises, more than as dead strategies.

## Warnings
- The direction run read every year (data use 2): the gain on 2016-2026 is not on unseen years. The fresh days are,
  and the strategy hardly traded there.
- Seven candidates of one family were judged; the best is shown.
- Part of the gain is a larger size (0.92 to 1.02), allowed by a shallower worst fall; Sharpe 2.149 to 2.176.
- It does not repair 2025: +0.2 %.

## What the layer does not cover
It explains losses in the five worst falls of 2016-2021. It does not ask why the portfolio stops **earning**, and reads
nothing after 2021 (`../reasoning/README.md`: "The other lever, earning more, is not covered"). The operator's
question is that second lever.
