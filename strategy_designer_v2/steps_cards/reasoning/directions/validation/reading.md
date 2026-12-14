# The four steps together: the reading (2026-12-14 ~00:50 UTC; expected outcomes: `expected.md`)

Campaign `v2first_20261213` on v8: `python3 reasoning/directions/helper/directions.py --campaign v2first_20261213
--python VENV --budget 3` (5 min 31 s: step 1 239 s, step 2 73 s, step 3 16 s, step 4 2 s; the gains file of step 4's
test reused).
| Expected | Happened |
|---|---|
| 1. stops by a named reason, at most 3 USD | "no rejected hypothesis left to answer" after turn 1; **0.1836 USD** |
| 2. ranked directions with theme, box, position, information, bar, rank, draw, seed, command | 10 files (`H001.json` .. `H010.json` and their `.theme.txt`), all fields present; seed 1912916039 (from the clock, recorded) |
| 3. the register | 10 hypotheses, all `research direction` (10 of 10 with room, 0 rejected, 0 needs information) |
| 4. a step back | none needed (nothing rejected) |
| 5. none out of the frame, no two (box, position) alike | 0 set aside; 10 distinct pairs (two directions share a box, rising agitated long, with two positions) |

**The ranked directions (top 5):**
| Rank | Hyp. | Box | Position | Expected gain drawn | Bar (the held strategies there: rest of the time / 5 falls) |
|---|---|---|---|---|---|
| 1 | H002 | choppy calm, long | hedge | +0.014 | +65.56 / −17.57 |
| 2 | H004 | rising agitated, long | rise without cost | +0.005 | +88.57 / −4.16 |
| 3 | H010 | rising agitated, long | both ways | +0.005 | +88.57 / −4.16 |
| 4 | H003 | falling calm, long | both ways | −0.000 | +46.59 / −8.27 |
| 5 | H005 | rising agitated, short | rise without cost | −0.000 | −3.51 / +0.04 |
Last: H001 (rising calm, long, both ways), −0.438: its box's 12 finds all lowered v8.
Top command: `python3 .../run_brief.py --run v2first_20261213_h002_run --python VENV_PYTHON --theme "$(cat
.../directions/v2first_20261213_run/H002.theme.txt)" --data-use 2 --target-box "choppy calm, long"`.

**Reading:** the chain works end to end and cheaply; what decides the order is step 4 (step 3 kept everything). Every
expected gain is within ±0.5 point because the chance is about 4 % everywhere: the ranking is mostly the draw.
