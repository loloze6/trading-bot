# Step 3 (room): the reading (2026-12-14 ~00:45 UTC; expected outcomes: `expected.md`)

**A defect found and fixed in the first run (before any reading was used).** The first run counted each coin-day once,
under the box of its first row. The comparison tool's `box` is the coin's regime and **each strategy's own side** at the
previous close (`compare.label`, the side from `B.P` per strategy), so one coin-day is in several boxes (long for one
strategy, flat for others). The first run's counts were impossible (H007, choppy agitated short: 0 coin-days in and out
of the falls but 0.66 points). Fixed in `room.py` (a box's coin-days: every coin-day with a row in the box; the whole:
every coin-day of the portfolio); test updated (a coin-day in two boxes). The run below is after the fix; the first
run's verdicts were 6 with room, 1 without (H007).

Campaign `v2test_20261213`, live v8; the portfolio's 5 deepest falls: fall 1 2025-07-22 to 2026-05-17 (17.24 %), fall 2
2022-11-05 to 11-09 (13.39 %), fall 3 2017-01-04 to 01-11 (12.51 %), fall 4 2016-06-16 to 06-22 (12.47 %), fall 5
2017-03-16 to 03-18 (12.33 %). Coin-days: 7,241 in the falls, 49,150 the rest of the time.
| Expected | Happened |
|---|---|
| 1. one verdict per open hypothesis, with numbers | 7 verdicts (the 7 open; H003, H005 `needs information`, not checked), every one kept with its numbers |
| 2. the place equals `falls_by_box` | 75 of 75 cells (5 falls and outside × 15 boxes) agree within 0.00005 points (the place's numbers are rounded to 4 decimals; not 1e-6 as written) |
| 3. fixed check: falling agitated long, rise without cost -> room | **not met: no room.** The box holds 495 of 7,241 coin-days in the falls (6.84 %) against 3,189 of 49,150 the rest of the time (6.49 %): not rarer in the falls |
| 4. one verdict by hand | H002 (choppy calm long, both ways) from `facts.json`'s `falls_by_box`: −6.302 (fall 1) −6.044 (fall 2) −5.227 (fall 3) = −17.573 < 0: room, as the code says. The fixed check by hand: 495/7241 = 0.0684 ≥ 3189/49150 = 0.0649: no room, as the code says |
| 5. rise with cost: room and bar | H008, H009: room, bars written |

**Verdicts: 7 with room, 0 without.**
| Hyp. | Box | Position | Points in falls / rest | Coin-day share in falls / rest | Verdict |
|---|---|---|---|---|---|
| H001 | rising calm, long | both ways | −22.63 / +100.55 | 11.0 % / 7.1 % | room |
| H002 | choppy calm, long | both ways | −17.57 / +65.56 | 11.1 % / 8.2 % | room |
| H004 | choppy agitated, long | hedge | −4.00 / +31.58 | 0.8 % / 3.8 % | room |
| H006 | rising agitated, long | rise without cost | −4.16 / +88.57 | 0.5 % / 12.4 % | room |
| H007 | choppy agitated, short | rise without cost | +0.66 / +0.49 | 1.2 % / 3.1 % | room |
| H008 | falling agitated, long | rise with cost | −0.43 / +16.23 | 6.8 % / 6.5 % | room |
| H009 | choppy calm, short | rise with cost | +0.31 / +5.71 | 7.6 % / 5.4 % | room |

**Findings for the designer (nothing changed):**
- Room kept 7 of 7 (and 10 of 10 in the campaign): the filter did not reject anything here. Every long box has negative
  points in the falls (the portfolio is long-heavy), so hedge and both-ways on a long box always pass; rise with cost
  never fails.
- The night's success box fails "rise without cost" by 0.35 points of share: 122-02.d1 stays out of 4 of the 5 falls,
  but the box itself is not rarer in the falls, because fall 1 lasts ten months and holds 7,241 coin-days of all kinds.
  The rule reads the box, not the strategy; one long fall makes "inside the falls" close to "any time".
