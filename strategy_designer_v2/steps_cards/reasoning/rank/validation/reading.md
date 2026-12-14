# Step 4 (rank): the reading (2026-12-14 ~00:45 UTC; expected outcomes: `expected.md`)

History (after the merges; last version v24, 148 candidates): **2,039 ideas tried; 519 placements in a box** (a
both-sides idea counts twice; none here), **21 finds placed**, overall rate 0.0405. **Not placed: 1,520
tried ideas and 92 finds** (their plan names no regime, a wider one such as "rising", or their side is unknown).
| Expected | Happened |
|---|---|
| 1. the judge on every placed find | 21 of 21 judged, 0 failed, 305 s with 3 at a time; 0 held by v8 (read by `remove`), 21 by `add`; 3 of 21 strengthen v8 (gain > 0) |
| 2. the four rising-volume finds of 2026-12-11 | **only 122-03.e3 is placed** (rising calm, long): −1.12, as on 2026-12-11. 122-01, 127-01.e1.e1.e1 and 127-03.e1 name the regime "rising" (no agitation): not placed by the one placement, so not in any box's gains; they would fall in rising calm long or rising agitated long |
| 3. gains by box, chance by box | below and in `ranking.json` |
| 4. same seed, same ranking | seed 20261214, run twice: identical (`draws`, `boxes_ranked`, `directions`; only `written` differs) |
| 5. rising calm long ranks low on average | **met**: mean rank 11.97 of 12 over 1,000 draws (seeds 0 to 999); its 12 finds all lower v8 (−1.12 to −8.13) |

| Box | Tried | Finds | Beta (a, b) | Gains of its finds (points) | Mean rank (1,000 draws) |
|---|---|---|---|---|---|
| rising calm, long | 67 | 12 | 12.040, 55.960 | -3.52, -8.13, -6.85, -2.53, -5.19, -2.91, -2.33, -2.91, -2.79, -1.37, -2.61, -1.12 | 11.97 |
| rising calm, short | 43 | 0 | 0.040, 43.960 | none (every box) | 4.30 |
| rising agitated, long | 63 | 1 | 1.040, 62.960 | +0.30 | 1.61 |
| rising agitated, short | 26 | 0 | 0.040, 26.960 | none (every box) | 4.82 |
| choppy calm, long | 36 | 3 | 3.040, 33.960 | -0.05, -2.12, +0.56 | 7.01 |
| choppy calm, short | 22 | 0 | 0.040, 22.960 | none (every box) | 5.39 |
| choppy agitated, long | 38 | 1 | 1.040, 37.960 | -0.47 | 9.70 |
| choppy agitated, short | 20 | 0 | 0.040, 20.960 | none (every box) | 5.75 |
| falling calm, long | 16 | 0 | 0.040, 16.960 | none (every box) | 6.09 |
| falling calm, short | 45 | 0 | 0.040, 45.960 | none (every box) | 6.49 |
| falling agitated, long | 84 | 4 | 4.040, 80.960 | -0.35, -0.35, -0.27, +1.25 | 8.04 |
| falling agitated, short | 59 | 0 | 0.040, 59.960 | none (every box) | 6.82 |

The ranking of `v2test_20261213`'s 7 directions, seed 20261214:
| Rank | Hyp. | Box | Position | Expected gain drawn |
|---|---|---|---|---|
| 1 | H002 | choppy calm, long | both ways | +0.0755 |
| 2 | H008 | falling agitated, long | rise with cost | +0.0745 |
| 3 | H006 | rising agitated, long | rise without cost | +0.0021 |
| 4 | H007 | choppy agitated, short | rise without cost | +0.0000 |
| 5 | H009 | choppy calm, short | rise with cost | -0.0000 |
| 6 | H004 | choppy agitated, long | hedge | -0.0031 |
| 7 | H001 | rising calm, long | both ways | -0.2963 |

**Findings for the designer (nothing changed):**
- Of 21 placed finds, 3 strengthen v8 (122-02.d1 +1.25, 103-02.g1.d1.b1 +0.56, 103-02.d1.e2 +0.30); the chance
  is low everywhere (4 %), so every expected gain is within ±0.5 point and the order of the untried boxes is set by the
  pooled gain draw (mostly negative): an untried box ranks above a tried box with mixed finds (mean ranks 4.3 to 6.8
  against 7.0 for choppy calm long).
- 82 % of finds (92 of 113) are not placed: the history the rank reads is a fifth of what the research learned.
