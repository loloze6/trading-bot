# One book, two answers from step 5: why? (2026-12-25; read only, no backtest)

**Corrected 2026-12-25 (checker C):** `rule.py`'s t is not on new bets: it reads every bar 0, h, 2h... with a forecast, ONE start of the grid. The count of books under 2 holds; the LIST in `rule.csv` cannot be used to say which book fails (97 of 159 change side with the grid's start).
Expected outcomes were committed before each count (`groups.py`, `plans.py`, `rule.py`). Nothing changed, no threshold moved.

**In short: the step does not ask every idea the same question. Each plan's writer chooses how to measure "real", and the choice moves t across 2. The largest lever is not slope or average: it is whether the coins of one day count as ONE piece of evidence or as many.**

## 1. The 291 common records (groups.csv)
- **20 books stand under 46 names** (guess: 12 and 28). The same position on every coin and day both records have. 5 more pairs are near (link 0.99 or more).
- **The answer on the common record differs in 3 of the 20.** In their own runs, none: every name is in the register because its own answer was "confirmed". The refused twins are not in it, so this count hides the question; section 2 does not.

| book | t under each name | answers | what differs |
|---|---|---|---|
| fall in a falling agitated market, 3 days (036-01.g1.b1, 047-01.b1, 034-01.b2.b1) | 2.48, 1.95, 1.95 | confirmed; inconclusive twice | the CASES: 1,330 new bets in 485 days, against 786 bars on a fixed 3-bar grid in 245 days |
| fall, next day (039-01, 031-01.g1, 033-01) | 2.12, 2.12, 2.12 | confirmed; inconclusive twice | the SUPPORTING CHECK: the top fifth of falls is above 0 (passes); the sized average must reach t 2 (1.55, fails) |
| fall, next day (030-03..., 031-04.g2) | 3.83, 1.87 | confirmed; inconclusive | the DAYS: each coin-day counted alone (28,207 pieces), against days summed (3,287) |

One group agrees by luck only: 032-01's five names have t of 2.03, 2.04, 2.88, 4.04, 4.04, for one book. The two 4.04 do not pool the days.

## 2. Every plan ever judged: same config, same coins, same period (plans.json)
2,125 plans, each criterion counted once. 75 books have 2 names or more on the same data (168 names).
| | seen | expected |
|---|---|---|
| Pairs of names that disagree on "confirmed" | **14 of 100** (17 of 118) | 20 |
| Two plans drawn at random | 41 | 33 |
| Books with a "confirmed" where another name says no | **10 of 32** | - |
- All 17 disagreements have the main t on two sides of 2; 10 have both between 1.5 and 2.5. The others are far apart: 060-02 against 060-01.b1 (short the rally, next day): slope 0.40, average 2.35; 020-02.c1 (broken support): average 0.53, slope 3.40 in size.
- So "is it real" depends mostly on the book. **But of the books some name confirmed, a third were refused under another name.**

## 3. The same book, the same cases, three questions (rule.json; 254 books counted once)
| question | reaches 2, of 100 books |
|---|---|
| AVERAGE: after a case, does the coin move more than usual? | 27 |
| SIZED: the same, weighted by the size of the bet: what the bet earns beyond the drift | 51 |
| SLOPE: is the return larger where the forecast is larger? | 58 |
- For 54 books of 100, at least two of the three disagree. Slope and average in 50, sized and slope in 34, sized and average in 25.
- **Days pooled or not** (told from the plans' and programs' words: approximate): 139 books whose test does not pool the days have a middle t of 4.46; the sized t with the days pooled is 1.96 on the same books. The 115 that pool: 2.68 and 2.03. On one slope, not pooling multiplies t by 1.55 (middle).
- Of the 206 books confirmed on the common record, **120 reach 2 on SIZED with the days pooled, 86 do not; 15 are under 1.** Of the 48 not confirmed, 9 reach it. For information: my cases sit on one fixed grid, another grid moves a t by some tenths, and 2 is not 1.9.

## 4. Which test asks step 5's question?
The card: does the market confirm the idea, and is "the action the forecast describes" supported. The action is a bet, of the forecast's size, on its side. **SIZED asks that.** A slope can be sure while the bets as a whole earn nothing beyond the drift (036-01.g1.b1: slope 2.48, plain average 0.97); an average ignores that the book bets more on larger signs. The shared definitions already say that the cases of a day are one piece of evidence (`common/measures.md`, 2026-11-23), but only for the SIZE of an idea: neither step 3's card nor its prompt asks it of the criterion.

## 5. Two names of one book in a portfolio?
- v8, v28: none.
- **v28's replay, once: step 9 (January to April 2019).** Five names, two books: the falling-calm slide of 134-01, three names of the 10-day book and two of the 20-day one, among its 24 strategies. The pair rule compares two strategies only from 365 days in their shared boxes; these books had held a position on 76 and 123 days by then. Under 365 days the rule says "not comparable", and not comparable is taken as distinct, even when the positions are the same to the last figure.

## Proposal for the operator (not a change)
**One general rule: step 5 measures every idea the same way, by code; the plan's writer chooses the forecast, the horizon and the situation, not the test.**
1. Main measure: the bets' unusual move over the plan's horizon, weighted by their size, on the forecast's side. Cases: one figure a day, with NO GRID (corrected 2026-12-25 after checker C, `checkerc/STEP5_DAYS.md`; it said "new bets, once per cell of the horizon", which keeps the grid's fault): the gain beyond the coin's drift of all bets still open, all coins together. To choose: every bar with a forecast (A) or new bets only (B). The coins of one day are one piece of evidence.
2. The slope (does more forecast bring more move?) and the plain average stay beside it as information.
3. The lines stay where they are (2, -2, the counts).

Gain: one book, one answer; t comparable between ideas. Cost: answers would move both ways, mostly from confirmed to inconclusive (86 of 206 and 9 of 48 by my count): every list built on "confirmed" would have to be read again. Effort: small in code (`idea_size.py` computes nearly all of it), a proof on fixed inputs, step 3's prompt shortened. Risk: an idea that claims only "more brings more" is no longer judged on its own words.

A second, smaller one: identical positions are the same bet, whatever the number of days (before the 365-day test).

Limits: the config decides "same book" in section 2, the positions in section 1; pooled or not is read from words; common records with holes are compared where both exist.
