# Topic 62 step 1: is the wrapper's doubled warm-up needed? (2026-12-04; purpose and outcomes written before the measure)

## Purpose
Topic 62's run (`TOPIC62_WARMUP_REGIME_RUN.md`, finding 4) found that the wrapper loads 2 × `required_bars` before
each window, so a strategy naming the agitation waits 950 days instead of its regime's 475, and 89 of 391 coin-windows
are lost. The operator's go (2026-12-04, read only, nothing changed in `trading-bot/`): is the doubling needed?
1. why the launcher doubles (its history); 2. the first bar at which the bot's strategy is ready, measured with the
bot's own code from a coin's first bar; 3. whether a value at a window's first bar depends on how much history was
loaded beyond the need; 4. one conclusion.

## Expected outcomes (before measuring)
- **o1, needed**: the strategy is first ready after about 2 × `required_bars` (as the launcher's note says), or values
  at a window's first bar change with the extra history; keep the doubling, explain it in topic 62.
- **o2, not needed**: ready at `required_bars` and values identical with `required_bars` or 2 × loaded; build plan
  for the operator's go (load `required_bars` once), proof by rerun.
- **o3, needed for some components only**: ready at `required_bars`, but some component kinds (an average with no
  end, a state held from bar to bar such as the regime's "held 20 days") give other values with more history; a rule
  per component kind.

## Result: o3, needed for one component kind only, and not as "twice"
No change to `trading-bot/`; no model call. Scripts and outputs: `runs/topic62_step1_first_ready_bar/`
(`first_ready.py` → `first_ready.json`: 6 plans × 4 coins; `stable_bars.py` → `stable_bars.json`: 4 plans × 2 coins).
Daily plans only; the 1h and 4h books were not measured.

### 1. Why the launcher loads twice (read)
The factor 2 (`core/launcher.py:983-990`, docstring 655-672; `DOC/USER_GUIDE.md` §5.1 "do not optimise 2x down to
1x") was proven when a component also had to store `_warmup` (= `required_bars`) values **after** becoming ready:
first ready at `required_bars + _warmup - 2`, so below 2 × `required_bars`. **Parked B** (operator ruling 2026-11-16,
`strategies/strategy_engine.py:574-581`, `set_warmup` note) removed that: readiness now counts the history values the
component's own ops ask for, and the rows once (`buffer >= required_bars`). The doubling's written reason is gone; the
launcher's note and the user guide were not updated. (Topic 62's run, finding 4, read the older reason.)

### 2. First ready bar, from the coin's first bar (the bot's `AdvancedStrategy`, fed bar by bar)
| Plan | Regime | `required_bars` | First ready bar (BTC, ETH, SOL, AAVE) | 2 × |
|---|---|---|---|---|
| 077-01.b1 | choppy agitated | 475 | 475, 475, 475, 475 | 950 |
| 067-02.b1.b1.d3 | choppy calm | 475 | 475 on all 4 | 950 |
| 047-01.b1 | falling agitated | 475 | 475 on all 4 | 950 |
| 074-01.b1.d2 | none | 61 | 61 on all 4 | 122 |
| 031-01.g1.g1.g1.g3 | none | 385 | 385 on all 4 | 770 |
| 032-01.b1.b1.e2.d1.d1.d2 | none | 114 | 114 on all 4 | 228 |
**Every plan is ready at exactly `required_bars`.** A regime strategy needs 475 days, not 950.

### 3. Does a value at a window's first bar depend on the history loaded?
Windows of 365 bars starting every 180 bars; forecasts from the window's first bar compared with the same strategy fed
the coin's whole history (24 plan-coins, 119,762 bars per setting):
| Plan | Loaded `required_bars`: bars differing (of compared) | largest gap | Loaded 2 ×: differing |
|---|---|---|---|
| the 3 regime plans, 031-01 | **0** (of 71,964) | 0 | 0 |
| 074-01.b1.d2 | **100** of 24,318 (0.4 %) | 2.99 (forecast units) | 0 |
| 032-01...d2 | **1,843** of 23,480 (7.8 %); 27 at a window's first bar | 15.05 | 0 |
Regime labels: identical in every case. The cause: the `standardise` op (z-score of a component's value over its
last `window` values) is counted ready after `min_periods` values (20, 23: `required_bars` = periods + min_periods − 1,
D-147), but its value keeps changing until its full `window` (60, 91) is filled. So "ready" comes before "stable".
**Stable bars** = for each component, its periods + its longest standardise window − 1; the regime detector's own
periods; the largest of these. Loaded exactly that many bars (`stable_bars.py`):
| Plan | `required_bars` | stable bars | 2 × | Bars differing, loaded stable bars (BTC, AAVE) |
|---|---|---|---|---|
| 077-01.b1 (regime) | 475 | **475** | 950 | 0 of 9,678 |
| 074-01.b1.d2 | 61 | **91** | 122 | 0 of 13,021 |
| 032-01...d2 | 114 | **181** | 228 | 0 of 12,604 |
| 031-01.g1.g1.g1.g3 | 385 | **385** | 770 | 0 of 10,408 |
So the doubling does protect results, but only for standardised components whose window is longer than their
min_periods, and only by chance: it covers them when the window is shorter than 2 × `required_bars` (not proven for
every plan). For a regime strategy, the 475 regime days already cover the components' windows: the second 475 days
change nothing.

## Recommendation (one): replace "twice" by "stable bars", for the operator's go (shared code, not built)
**The rule:** load before each window the bars after which every value is stable = max(regime detector's periods;
for each component, its periods + its longest standardise window − 1). One rule for every component kind; readiness
(`required_bars`) unchanged, so the live bot and Parked B are untouched.
1. **Build (smallest standard change):** `AdvancedStrategy.stable_bars` (in the bot, beside `required_bars`, computed
   as above from the components' own specs); `launcher.py` prefetch = `stable_bars` instead of `2 * required_bars`,
   and its docstring and `USER_GUIDE.md` §5.1 updated with the reason; step 4's `common/coins.py` asks `stable_bars`
   (drop `PREFETCH_FACTOR`), so `plan_warmup` and `detector_warmup` follow (950 → 475 days).
2. **Proof by rerun** (fixed plans, coins, windows; files compared one by one): a book naming no regime with a short
   warm-up (074-01.b1.d2), one with a long one (031-01: 770 → 385 days), one regime book (077-01.b1), on the 25
   portfolio coins' common record. Expected: on the coin-windows both runs hold, **identical files**; the named
   difference = the coin-windows added (for a book naming the agitation, 302 → about 391 of 800). Risk to watch: a
   hole of more than one day inside the old 950-day load but not the new one could change the gap rule's history
   reset; the comparison shows it if so.
3. **Then rerun:** step 4's common records of the regime books and of the books whose warm-up shrinks (031-01: 770,
   011-01.b2.b2: 962, 026-03: 790 days), then steps 5, 6 and the portfolio (v13) on them; the research draw's
   `detector_warmup` changes the drawable coins of future runs only. Not measured: the 1h and 4h books, and the
   regime's "unknown" days (18 %, seen in topic 62's run).
