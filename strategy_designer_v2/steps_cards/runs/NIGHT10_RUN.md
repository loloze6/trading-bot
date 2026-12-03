# Night 10 (2026-11-28): four boxed runs in the new data use, fed first by the earlier untested ideas (written before the runs)

**The operator (2026-11-28, about 01:30 Paris):** "Go for 1, 2. Then possible to do the continuation of 2 with the
research on these ideas? And 3 with 40 usd"; "For the night 100 budget max"; "if you see that we did not reach 100,
you can open a new session or continue ideas existing until 100"; sessions on Sonnet, or Opus when complex; in the
morning, "see also if we do not overspend tokens on top of judging what they add to portfolio". Standing rules:
`NIGHT_RULES.md`.

**Since the pilot** (`PILOT_A4_RUN.md`): the windows counted before the engine runs and the draw among coins with
history, the side read on the idea, the brief's coins by code (A12, joined); the seeded run showed steps 9 and 10, B12's
skip and the direction check; the earlier ideas' sides (324 ideas, 1.82 USD, `BUILD_IDEA_SIDES.md`, joined). No other
change: no pilot is needed again (NIGHT_RULES, before the night, 3).

## Purpose
One question: **do the earlier ideas never tested, and a search held in one box, give strategies that add to the
portfolio where it earns nothing (the falling years), measured by what the night adds to the portfolio (A8)?**
The portfolio before the night: v4, 11 strategies; by year +18 to +54 % in 2016-2021, 2023, 2024; +6.7 % in 2022,
-1.7 % in 2025, +0.8 % in 2026.

## The runs
| Session | Run | Box (named, so that four runs do not all take the rule's one pick) | Earlier ideas it takes (B13) | Budget |
|---|---|---|---|---|
| A | `night10_fallcalmlong_run` | falling calm, long (the rule's first pick) | 8 | 10 USD |
| B | `night10_fallcalmshort_run` | falling calm, short | 62 | 10 USD |
| C | `night10_fallagishort_run` | falling agitated, short | 97 | 10 USD |
| D | `night10_riseagilong_run` | rising agitated, long (the rule's third; its second, rising agitated short, gave 0 of 10 in the pilot, shorts losing on every coin) | 7 | 10 USD |
Each: its own session (Sonnet) and branch `night10-<name>` from the working branch; `run_brief --data-use 2 --target-box
"<box>" --theme "The run's target box: ..." --budget 10` (step 1 writes the brief from the box alone). Choppy boxes:
parked (topic 56). The side pass's 1.82 USD and these 40 make 41.82 of the night's 100.

**The rest of the budget (to 100 USD), decided when the four end, written here before it starts:** first a run that has
a confirmed idea or a candidate is resumed with more budget; otherwise a new run in the box with the most earlier ideas
still untested.

## Expected outcomes (by the counts)
| # | Outcome | Shown by |
|---|---|---|
| N1 | The night adds to the portfolio | `addition.py` on the night's runs: the portfolio with them above the portfolio without, on the whole record or on the weak years (2022, 2025, 2026) |
| N2 | Candidates that add nothing | confirmed and profitable strategies, their common records made, the portfolio unchanged or lower |
| N3 | Nothing confirmed and profitable | as the pilot (0 of 22): the boxes, or the data per run, do not give tests that confirm |
| N4 | The machinery fails | a failed turn, a refused step, a common record or a portfolio update that does not run |
Also counted: per run, tested, confirmed, profitable, "no effect", repairs skipped, 7.g not called, earlier ideas taken
and tested and what they gave against the run's own ideas, ideas outside the box, usable coin-windows; the spend in
research calls per step; **each session's own token cost** (the operator's question).

## During the night (the designer's watch)
- **About 03:10 Paris, runs C and D ended, 03:14 run A** (their sessions' final reports):
  | Run | Box | Spent | Tested | Confirmed | Profitable | "No effect" / unclear | Stopped at step 3 (a measure missing) |
  |---|---|---|---|---|---|---|---|
  | A | falling calm, long | 10.02 | 10 | 1 (050-02.b1, fails Calmar alone; 7.d called on it) | 0 | 4 / 5 | 0 |
  | C | falling agitated, short | 10.19 | 7 | 0 | 0 | 6 / 1 | 3 (the components step answered 3 wishes, 2.59 USD) |
  | D | rising agitated, long | 11.23 | 6 | 0 | 0 | 5 / 1 | 1 (one 7.c call of 21 minutes, 4.45 USD for one idea) |
- **The rest of the budget, first choice (written before it starts, 03:20 Paris):** spent so far 33.26 USD (the side
  pass 1.82, A, C, D), run B still running (10). **Run A is resumed with its budget raised from 10 to 25 USD**, by the
  rule written above: it is the only run with a confirmed idea (050-02.b1, "a week's rise in a calm downtrend
  continues", t +2.15, failing step 6 on Calmar alone, its repairs written) and it has 5 unclear ideas (a sign of an
  effect) against 1 or none in C and D. Expected: (R1) a repair or a clearer test gives a confirmed and profitable
  strategy, its common record and a portfolio update follow; (R2) more confirmed, none profitable; (R3) nothing more
  confirmed. C and D are not continued: nothing confirmed, 1 unclear each.
- **About 03:22 Paris, run B ended; about 04:20, run A's continuation ended** (budget 25): nothing more confirmed.
- **The rest of the budget (41.55 USD) is not spent** (decided 04:30 Paris): no run has a line worth following (A's
  three repairs did not pay, its clearer tests did not confirm), and the account's weekly usage shows a warning.

## Reading
(2026-11-28, about 04:40 Paris; from the sessions' final reports; the four branches `night10-*` are **not merged**:
their records, and the measures the components step built on them, wait for the morning merge)

**Outcome: N3, nothing confirmed and profitable.** No candidate, so no common record, no portfolio update: the
portfolio is v4, unchanged; `addition.py` has nothing to measure (what the night adds: nothing).

| Run | Box | Spent (USD) | Tested | Confirmed | Profitable | "No effect" | Unclear | Stopped at step 3 (a measure missing) | Earlier ideas taken / tested |
|---|---|---|---|---|---|---|---|---|---|
| A | falling calm, long | 25.00 | 18 | 1 | 0 | 12 | 5 | 3 | 8 / 2 |
| B | falling calm, short | 10.21 | 8 | 0 | 0 | 8 | 0 | 2 | 62 / 5 |
| C | falling agitated, short | 10.19 | 7 | 0 | 0 | 6 | 1 | 3 | 97 / 6 |
| D | rising agitated, long | 11.23 | 6 | 0 | 0 | 5 | 1 | 1 | 7 / 1 |
| All | | 56.63 | 39 | 1 | 0 | 31 | 7 | 9 | 174 / 14 |
With the side pass (1.82): **58.45 USD of the night's 100.**

- **The one confirmation:** A's 050-02.b1 ("a week's rise in a calm downtrend continues", t +2.15), a clearer test of an
  earlier idea; it fails step 6 on Calmar alone; its three repairs (7.d, called for real for the first time): 2 unclear
  failing Calmar, 1 "no effect". Two ideas of that line read outside the box (no `side:` line: written by 7.b from an
  earlier idea without one): visibility worked.
- **The earlier ideas:** 14 tested of the 174 taken, 0 confirmed (13 "no effect" or unclear; the confirmation is a
  child of one). The operator's question (could they give specialists?): on these 14, no.
- **Machinery:** no failed step, no refusal; every idea in its box by the journal but A's two. 9 ideas stopped at step
  3 for a missing measure; the components step built for them (at least 6.9 USD of the 56.6, in A, B, C), and with
  10 USD a run most were not tested after the build. One 7.c call ran 21 minutes (D: 4.45 USD for one idea; topic 29).
  The sessions did not report the usable coin-windows (not asked of the files: to add to the run's table).

**The cost in tokens (the operator's question):**
| Session (all on Sonnet) | Its own cost (USD) |
|---|---|
| Run A (with its continuation) | 2.03 |
| Run B | 1.42 |
| Run C | 0.60 |
| Run D | 1.27 |
| The earlier ideas' sides (build and pass) | 1.31 |
| The universe's measurement | 1.53 |
| The six | **8.16** |
The designer's own session is the large one: its context holds 774,000 tokens (of 1,000,000), read again at every
turn, and every message from a session is a turn. The account's 7-day usage shows "warning".

**Step back: what does it show, and what one change would a practitioner make?**
- In the new data use, 61 ideas tested (the pilot's 22, the night's 39): **1 confirmed, 0 profitable.** In the old one
  (nights 7 to 9): 157 confirmed of 477, 1 in 3. The seeded run: of 12 strategies confirmed in their own runs, 7 not
  confirmed on a run's 8 drawn coins.
- So either the old confirmations leaned on the 6 research coins, or a test on 8 drawn coins (about 115 usable
  coin-windows, BTC-heavy, half of them young coins) is too weak to confirm a real effect. The night cannot tell which,
  and more runs of the same kind would not either.
- **The one change: measure the test before searching more.** 101 strategies are confirmed on the 25 coins' common
  records: how often does each confirm on 8 drawn coins, and on 12 or 16? No model call. If a real effect confirms
  rarely on 8 coins, a run needs more coins; if it confirms as on 25, the boxes are the cause.

## The nights compared, and where night 10's money went (2026-11-28, the operator's question)
| Night | Data use | Research calls (USD) | Ideas tested | Confirmed | Confirmed and profitable | USD per tested idea |
|---|---|---|---|---|---|---|
| 8 (`NIGHT8_RUN.md`) | old (6 fixed coins) | 241.55 | 179 | 48 | 8 | 1.35 |
| 9 (`NIGHT9_RUN.md`) | old | 256.10 | 184 | 58 | 11 | 1.39 |
| 10 | new (8 drawn coins) | 56.63 | 39 | 1 | 0 | 1.45 |
- The cost of a tested idea did not move; the share confirmed did (about 1 in 3 or 4, then 1 in 39).
- The sessions' own token cost is recorded for night 10 only (8.16 USD for six sessions, table above): no comparison
  with nights 8 and 9 is possible. The designer's session was the large cost (774,000 tokens read at every turn);
  the fresh session of 2026-11-28 cost about 2.5 USD in its first two hours.

| Where night 10's research money went without a result | Cost | Possible change (none built, none decided) |
|---|---|---|
| Measures built for 9 ideas stopped at step 3, most not tested after the build | at least 6.9 USD of 56.6 | build a measure only when its idea would be the next one tested (next steps E14) |
| One 7.c call of 21 minutes for one idea | 4.45 USD | topic 29 (a model call that runs away): the operator's decision on a time limit |
| 31 of 39 ideas "no effect" | about 45 USD | B15 (`B15_RUN.md`): the test sees 3 real effects of 4 on 8 coins, so the ideas, not the test; 12 coins per run from 2026-11-28 |
| Designer turns caused by the sessions' messages | not measured | done: a session writes at its start, on the unexpected, at its end |

## The morning merge (2026-11-28, about 09:40 Paris; the operator's go, "Go for all")
`night_merge` on the four branches, in the night's order (A, B, C, D), onto `ccr-6624e33e-aakrpv` at `d040bf5374`:
| Branch | Conflicts resolved by rule |
|---|---|
| `night10-fallcalmlong` | 0 |
| `night10-fallcalmshort` | 5 (the brief index, the catalogue, the component index and journal, the components file) |
| `night10-fallagishort` | 5 (the same files) |
| `night10-riseagilong` | 1 (the brief index) |

**The measures built in the night:** 7 new classes (`UpDayVolumeShare`, `UpDownMeanVolumeRatio`, `DownBarVolumeFade`,
`DownDayVolumeShare`, `DownUpVolumeSkew`, `UpperWick`, `OpenRiseGivebackShare`); 2 existing classes given a new setting
(`VolatilityScaledDistanceFromHigh`: `extreme` "high"/"low"; `ScaledFallRangeMultiple`: `side` "down"/"up"); none
removed. `VolatilityScaledDistanceFromHigh`'s default name changed (`VolScaledDistFromHigh` to `...FromExtreme`):
no config is affected, the engine names every component by its config `id` (`strategies/regime_engine.py`).

**Proofs:**
- What an existing config gets is unchanged: the two changed classes, before and after the merge, with each of the 11
  settings existing configs use, on BTC, ETH, SOL daily bars and BTC's last 3,000 hourly bars: 122,617 values
  compared, 0 differences.
- One real call: step 4 rerun on night A's `089-01_calm-decline-up-volume-share_1d` (a new class) with its run's data
  use: 138 of 138 `metrics.json` and 138 of 138 `forecast_distribution.csv` identical to the session's (8.6 minutes).
- Tests: cards 260 passed; bot 1692 passed, 16 skipped.
- The portfolio update: "the list of candidates (131) is that of v4: no new version", as expected.

**Not done: the register's rebuild** (`ideas_similarities_check.py --all`) failed, so `night_merge` stopped before its
last steps (run by hand above). It needs every book's returns, which are kept only on the machine that made them, not in
git; this container is fresh ("bars not found ... rerun step 4"). Nothing is lost: only night A changed the register
(its one confirmed book, written by its session), so the merged register is that session's. Noted as a defect in
`topics/NEXT_STEPS.md` (E13).

Brief numbers used by more than one brief: 086 (4 briefs), 087 (3), 088 (2) added by the night; reported, not renumbered (E3).
