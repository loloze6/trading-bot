# Night 11 (2026-11-28 to 29): the short versions of the effects the mirror test confirms (PREPARED, not launched)

**State:** prepared on 2026-11-28, about 22:05 Paris, while B18 and B19 run. **Nothing is launched before the two
readings and the operator's word** (the operator: "in any case I will tell you before going for the night").
Standing rules: `NIGHT_RULES.md`.

## Purpose
One question: **for the rising-market effects that still hold on prices turned upside down (`B19_RUN.md`), does the
workflow find their real short versions, on real prices, confirmed and paying, where the portfolio earns nothing (the
falling years)?** Judged by what the night adds to the portfolio (`addition.py`, A8).

Why this night: night 10 searched the falling markets from the box alone and found nothing (39 ideas, 1 confirmed).
The mirror test gives a list of effects that exist in rising markets and are checked on turned prices: a place to start
that a measure supports.

## The runs (at most 4, chosen after B19's reading by one rule)
- **Which effects:** the strategies of B19's sample confirmed on turned prices, strongest t on turned prices first;
  one run per effect, at most 4. None confirmed, or fewer than 3: **no night** (B19's R3).
- **Each run:** its own session (Sonnet) and branch `night11-<name>`, from the working branch;
  `run_brief --theme "<the effect's theme below>" --run night11_<name>_run --data-use 2 --budget 15`.
- **No target box.** A boxed run first takes every untested idea already written in its box (B13): four runs in the
  falling boxes would test the same earlier ideas (97 wait in "falling agitated, short"; night 10 tested 14 of them, 0
  confirmed) in place of the mirrors. The theme itself says where the effect lives and that it is sold short.
- **12 coins per run** (since 2026-11-28, B15). The draws by the runs' names hold 12 coins in 6 categories (checked).
- **Budget: 15 USD a run, 60 at most.**

## The themes, written before the mirror's results (one per sampled strategy; the run uses its effect's line as it is)
Each states the effect turned over, in plain words, and nothing about what a test should find.
| # | The rising-market strategy (B19's sample) | Its theme, turned over |
|---|---|---|
| 1 | monthly rise, weekly continuation (1h) | A coin that has fallen over the last 30 days keeps falling over the next 7 days, more so the larger the fall; sold short. |
| 2 | pullback inside a rising week (4h) | While a coin's last 7 days are down, a close well above the lowest low of the last two days (a bounce) is followed by a fall over the next days; sold short. |
| 3 | depth-graded plunge rebound in uptrends (1h) | In a coin that has fallen over the last 30 days, a large one-day rise, measured in its usual daily moves, is given back over the next 4 days; sold short. |
| 4 | deep dips in uptrends rebound (4h) | In a coin that has fallen over the last 30 days, an unbroken run of rising 4-hour bars with a large gain is followed by a fall over the next three days, larger the longer the run; sold short. |
| 5 | nearness to the 52-week high in a rising month (1d) | A coin closing near its 52-week low, far below its 52-week high, while its last 30 days are down, keeps falling; sold short. |
| 6 | a break above the 20-day high continues (1d) | A daily close below the coin's 20-day low is followed by a fall over the next 5 days, larger the further below the low it closes, counted in its usual daily swings; sold short. |
| 7 | high RSI, trend continuation (1d) | A coin whose 14-day RSI is below 50 falls over the next 10 days, more so the further below 50, and most while its last 60 days are down; sold short. |
| 8 | flat day after a strong rise (1d) | After a 5-day fall, a day that closes near its open with a range at least as wide as usual is followed by a further fall; sold short. |
| 9 | scaled up-week continuation (1d) | A week in which a coin fell, measured against its usual swing, is followed by a further fall over the next 3 days, larger the larger the scaled fall; sold short. |
| 10 | new closing high continuation (1d) | A coin below its close of 28 days ago, closing near its lowest close of those 28 days, keeps falling, most at a new closing low; sold short. |
| 11 | a wide day extends an up run (1d) | In a coin that has fallen over the past 6 days, a day with a range wider than usual is followed by a further fall over the next 3 days, larger the wider the day; sold short. |
| 12 | weekly momentum in a rising month (1d) | While a coin's last 30 days are down, the larger its fall over the last 7 days, the larger its fall over the next 7; sold short. |
Note: theme 2 is close to night 9's own find ("a bounce in a falling market fades", 074): if it is among the runs,
the reading compares the two.

## Expected outcomes
| # | Outcome | Shown by |
|---|---|---|
| N1 | The night adds to the portfolio | `addition.py`: the portfolio with the night's candidates above the portfolio without, on the whole record or on the weak years (2022, 2025, 2026) |
| N2 | The mirrors are real and do not pay | confirmed strategies, none profitable (the short side pays less than the turned prices said: a real short earns 50 % on a fall that counted 100 %) |
| N3 | The mirrors are not confirmed on real prices | fewer confirmed than the mirror test promised: step 3 does not write the mirror, or the effect was the turned prices' own |
| N4 | The machinery fails | a failed turn, a refused step |
Also counted: per run, ideas on the theme and discoveries, confirmed, profitable, spend per step, the measures built,
each session's own token cost; the results on the calmer and the wilder half of each run's coins (B17, B18).

## Secured before the night (2026-11-28)
- `run_brief`'s options read on its card; `--data-use 2` writes the run's 12 coins.
- The pilot rule (NIGHT_RULES, before the night, 3): no step changed since night 10; what changed is the number of
  coins (8 to 12) and night 10's merged measures. One real call on 12 coins: see below.
- **One real call on 12 coins (done, about 22:05 Paris):** step 4 on night 10's plan `089-01_calm-decline-up-volume-share_1d`
  with the data use `run_brief` would write for `night11_mirror_a_run` (12 coins: BCH, ADA, XMR, CRV, GRT, DOGE, DOT,
  BTC, ATOM, ETH, AAVE, INJ): 195 coin-windows run in 4.6 minutes; on the 5 coins shared with night 10's own run, 91 of
  91 `metrics.json` identical; step 5 with the stored `measure.py` runs on the record (999 bars against 699 on 8
  coins).
- **Not secured, and why:** step 3 writing a short strategy for each theme (a model call: only a run shows it; night
  10's short boxes ran without a failed step); the measures a theme needs that do not exist yet (the components step
  builds them, at a cost: night 10 spent at least 6.9 USD of 56.6 on builds).

## After B18 and B19 (2026-11-29, about 00:40 Paris)
- B19: 1 of 12 confirmed on turned prices. **By the rule written above (fewer than 3): no night of mirror runs.**
- B18: no coin rule (`B18_RUN.md`).
- **Proposed to the operator in its place, as a new decision (not launched):** two runs, 15 USD each, 12 coins, no box,
  on the two things B19's table points to in a fall:
  | Run | Theme | Where it comes from |
  |---|---|---|
  | `night11_spike_run` | theme 3 above, as written before the results: "In a coin that has fallen over the last 30 days, a large one-day rise, measured in its usual daily moves, is given back over the next 4 days; sold short." | the one mirror confirmed (t 4.97) |
  | `night11_lowrebound_run` | "A coin below its close of 28 days ago, closing near its lowest close of those 28 days, rises over the following days, most at a new closing low; bought." | the strongest reversed mirror (t 4.89 the other way). Written after the result: the run's own test on real prices judges it; chosen as the most extreme of 12, so expect less than 4.89 |
  Expected outcomes: as N1 to N4 above, per run.

## Launched (2026-11-29, about 00:45 Paris; the operator: "Go")
The two runs above, as written: `night11_spike_run` (branch `night11-spike`) and `night11_lowrebound_run` (branch
`night11-lowrebound`), each its own Sonnet session, `run_brief --theme "<its theme>" --data-use 2 --budget 15`, no
box, 12 coins. 30 USD. The operator asked what else could bring the night to 50 USD: a third run is proposed to them
(theme 4 above, the second strong mirror, t 3.20, on 4-hour bars, 20 USD); it starts only on their word.
- **Third run launched (about 00:45 Paris; the operator: "Go"):** `night11_riserun_run` (branch `night11-riserun`),
  theme 4 above as written before the results, `--budget 20`. The night: 50 USD.
