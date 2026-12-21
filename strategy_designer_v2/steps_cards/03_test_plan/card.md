# Step card 3: Test plan (2026-11-10)

## Business objective, one question
How will we know whether this idea is real?

**Establish, before any data is seen, how an idea will be tested: a strategy that trades what the idea says, and the measure and thresholds that will confirm or reject it, or why it cannot be tested.** (operator, 2026-11-15)

## Input
(With the strategy config guide, the component catalogue, `../common/backtest_record.md`, `../common/forecast.md`, `../common/measures.md` and `../common/regime.md`, so that every measure can be computed from what the backtest records.)

One idea, from step 2 or from a step 7 analysis, with its brief. Step 3 reads only these fields of the idea file: `brief`, `instruments`, `bar`, `period`, `regime`, `Idea:` and `Consequence:` (operator, 2026-11-14), and its brief (code applies the brief's `side:` line). Everything else (a step 7 idea's `Why:`, with numbers measured on the data; a source line) is left out by code, so the plan is written closed book.

## Output
One test plan per idea, with one of three outcomes: **plan**, **untestable** or **missing-components**.

## What a test plan is
**A test plan is the one way we will check an idea against the market data, fixed before we look: what we measure, against what, on which data, and which result would confirm the idea and which would reject it.**

- **One test per idea.**
- **The vessel is the strategy config:** the test is a config the engine runs. Its hard rules apply:
  - every forecast is graded (no on/off);
  - `standardise` is the first transform of every component;
  - a regime (an on/off condition around a graded component) only when the idea itself is a condition;
  - no constant inside a regime.
- **Fidelity comes first.** The idea is split into three parts:
  - **the situation:** what the market shows at a bar;
  - **the comparison:** what the situation or the outcome is judged against, if the idea has one;
  - **the outcome:** what the price does next, and which way.

  Each part is **kept** (measured as the idea states it), **adapted** (the same thing, in the only form the config's logic allows) or **replaced** (a different quantity). The allowed adaptations are those the guide's design principle and its list of what the config cannot express force: a threshold on the idea's strength made graded, "after X" made "while X". **The idea's situation is never graded away** (operator, 2026-11-23; topic 47, N3; `runs/STEP3_SITUATION_RUN.md`): when the idea says when a position exists ("only", "when", "after", "heavy", "the deepest"), the situation is a regime and the forecast inside it is graded; a level without a number takes the brief's value, else the most common convention (a holding period is kept since 2026-11-19: `strategies.min_holding_bars` = the horizon in bars, set by code from the plan's horizon line like the sizing block, `common/forecast.md` 7). Settings from the brief or from convention are not adaptations.
- **The verdict transfer:** "if this test confirms, is the idea confirmed; if it rejects, is the idea rejected?". It is yes only if both answers are yes.
- **The three outcomes:**
  - **plan:** no part replaced, and the verdict transfer is yes. Its **fit** is *exact* when every part is kept, and *adapted* otherwise. Code works the fit out from the fidelity lines.
  - **untestable:** a part needs something outside the config's logic: data a strategy cannot read (`../common/data_available.md`, the same block steps 1 and 2 are given), or anything the guide says the config cannot express.
  - **missing-components:** everything is in what a strategy reads (the coin's own bars, its feeds, the other coins of the run's list read together, the market-wide series) and the config's logic could hold it, but no catalogue component computes a part, alone or combined. The idea goes in the component wish list.

  Neither refusal is a failure. A plan is never forced by replacing a part.

  What a strategy reads is told to this step the way it is told to steps 1 and 2 and the components step: the prompt's `{{DATA_PROVIDED}}` is rendered from `../common/data_available.md` (`lib.with_common`), never written here (operator, 2026-12-21; `runs/B1221_STEP3_DATA_RUN.md`).

## What a forecast is
**The forecast is a number computed at each bar's close, for one coin, from the idea's indicators. It sets the position the idea calls for: the share of the portfolio held in that coin. Positive means long, negative means short, and the size grows with how strongly the indicators show the idea's situation. Zero means no position.**

- The chain: indicators → forecast → position. A change in the forecast changes the position: it opens, adds to, reduces or closes it.
- The price move times the position gives the portfolio's gain or loss on that bar. The portfolio's value rises when the position's side matches the price's direction.

## The forecast's scale
**The forecast's scale is how large it is on the bars where the strategy speaks (its regime has a strategy and its
forecast is not 0): on average 10, in absolute value, capped at 20, so that a position at the usual forecast carries
the risk the sizing aims at, the same for every strategy** (`../common/forecast.md`, point 3; `../common/sizing.md`).

- `standardise` at target 10 gives that only for a component that speaks on every bar. A component that is 0 on most
  bars, or read only in a regime that picks its extremes, averages far below its size when it speaks: at target 10 it
  sits at the cap (on/off). Until 2026-12-07 the model then guessed a lower target (73 of 1,908 configs, 12 values from
  0.15 to 20; `../runs/F9_FORECAST_SCALE_RUN.md`).
- **Measured, with `--scale measured`** (operator, 2026-12-07; F9): the code sets every forecast component's target,
  never the model. It runs the strategy's forecast, with every target at 10, on the plan's coins and bar size over the
  plan's folds, finds k so that min(20, k × |forecast|) averages 10 on the bars it speaks, and sets each component's
  target to 10 × k^(1/p), p the power the component is raised to after its standardise (`signed_power`'s exponent; 1
  without one): every component, and the forecast, is then k times larger. A target the model wrote is dropped; its
  `cap` is kept. One number per strategy: two components keep the balance target 10 gives them (074-01: its guessed
  2.5 on one component was a balance, now gone).
- **What the measure reads, and why it cannot leak:** the indicators' values on the plan's research data (the coins,
  the bar size and the folds of the plan's header, the warm-up before the first window), through the strategy's own
  components; never a bar after the plan's last window, never the unseen dates or the sealed holdout, never a return,
  a position or a result. It sets how large the positions are, never their side or their timing; the plan is still
  fixed before any result is seen. Checked: on BTC the measure's forecasts are those of step 4's record of the same
  plan, bar for bar (119 of 119).
- **`--scale standard`** (the default, until the operator switches it on in `run_idea`): the config as before, the
  model's target kept.

## The fields of a test plan
**Header, written by the script:**
1. **idea, brief**
   - For: what is tested, and from which theory.
   - Used by: step 4, step 5, the operator.
   - Without it: a result cannot be traced to its idea.
2. **data-instruments, data-bar, data-period:** from the idea's header, else the default: BTC, ETH, LTC, XMR, XRP, ZEC (`DEFAULT_DATA`: the cached coins with data in all four folds when it was set; with 66 coins' files today, BCH, DASH and ETC also have data in all four folds), 1d, folds A, B, C, D (24 windows). One idea has one bar size, decided before the test (`--bar` exists for exercises only). The model is told them; it does not choose them. The config has no key for them.
   - For: where and on what bars the test runs.
   - Used by: step 4.
   - Without it: step 4 picks the data, and the plan's settings (which depend on the bar size) may not fit.
3. **outcome:** plan, untestable or missing-components.
   - For: whether the plan goes to step 4.
   - Used by: step 4, the index.
   - Without it: a refusal has to be read to be recognised.
4. **fit** (plan only): exact or adapted, worked out by code from the fidelity.
   - For: at a glance, whether the test is the idea exactly or an allowed adaptation.
   - Used by: the operator, step 5.
   - Without it: an adapted test can be read as the idea itself.
5. **catalogue:** the component catalogue's version when the plan was written (the first 12 hex digits of its SHA-256,
   `common/lib.py`; 2026-11-17).
   - For: telling a refusal written before a component was added from one written with it.
   - Used by: the components step's unblocking rule (`../components/card.md`).
   - Without it: an idea refused for a component that exists would be unblocked and refused again without end.
6. **regime-method:** the regime's method, declared once for the strategy (`../common/regime.md`, the regime's contract,
   rule 1; 2026-11-30): its name and its settings, `standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing":
   90, "year": 365, "hold": 20}}` today (`common/regime.py`, `method_text`), on every plan, whether its idea names a
   regime or not. The regime's components in the config are built from these settings.
   - For: the one place that says how this strategy's bars are put in regimes.
   - Used by: step 4 (it computes each bar's regime by this method and writes it in the record).
   - Without it: each later step would have to decide the regime's rule for itself (before 2026-11-30, step 5's
     programs did, 424 of 466 with the old rule).

**Body, from the model:**

6. **Fidelity** (always): one line each for the situation, the comparison and the outcome (the idea's part, then kept, adapted with how, or replaced with by what), and the verdict transfer (yes or no, with one sentence).
   - For: the proof that the test is the idea, or the part that stops it.
   - Used by: the operator, step 5; code checks that it agrees with the outcome.
   - Without it: a test of a different idea can pass as this one.
7. **Reason** (refusals only): why it cannot be built, in one or two sentences.
   - For: the refusal, explained.
   - Used by: the operator.
   - Without it: a refusal cannot be challenged.
8. **Forecast** (plan only): the forecast the config computes, in plain words.
   - For: the config, readable without JSON.
   - Used by: the operator, step 5 (which bars carry a position).
   - Without it: only the JSON says what is traded.
9. **Config** (plan only): the file name of the strategy config.
   - For: the test, in the engine's language.
   - Used by: step 4.
   - Without it: nothing to run.
   - **Sizing, added by code, the same for every plan** (operator, 2026-11-13; the engine's `strategies.sizing` block, as in v1): the forecast stays the signal, capped at ±20; the allocation is forecast ÷ 10 × target ÷ the coin's realised volatility over the last 60 days (in bars of the bar size), capped at 2×, the target being a 2 % daily move (0.382 a year). A more volatile coin gets a smaller position. The model does not write it.
   - **The holding period, added by code, the same rule for every plan** (operator, 2026-11-19 and 20; `../common/forecast.md`, point 7): `strategies.min_holding_bars` = the plan's horizon in bars (field 10), so each bet the forecast makes is held for the idea's horizon; never written by the model (`helper/make_test_plan.py`, `add_holding`). Checked on 2026-11-21: in all 214 plans with it, it equals the horizon.
   - **The idea's regime, built by code** (operator, 2026-11-24; topic 49, `../common/regime.md`): for
     an idea with a `regime:` line (its trend, its agitation or both), the code adds the regime to the regime
     detector: `regime_trend` (`MovingAverageAgeComponent`, period 200 days, `max_bars` 20 days) and/or `regime_agitation`
     (`VolatilityMedianAgeComponent`, `vol_period` 90 days, `lookback_period` 365 days, `max_bars` 20 days; B23,
     2026-11-29, `common/regime.py`), and one veto for each condition the
     bar does not meet, sending it to a regime with no position. The model writes the forecast as if the regime were
     not there. The plan says so in a `Regime:` line. The components' settings are the declared method's (header
     field 6, `regime-method`). Why: a regime is part of the idea, fixed before its test, built
     the same way for every idea (topic 44, P10 pilot: a regime chosen after the results repeats in 50 % of cells).
   - **The forecast's scale, measured by code** (`--scale measured`; "The forecast's scale" above): every forecast
     component's `standardise` target, from the plan's research data; the plan says so in a `Scale:` line (k, the
     bars it was measured on, the targets) and the measure is saved beside the config (`<plan id>_scale.json`: k, the
     coins, bar and folds, the speaking bars per coin, the average and the share at the cap at target 10 and after).
     Why: one rule for every strategy's scale, measured, never guessed.
   - **The brief's side, enforced by code** (operator, 2026-11-22; topic 45, `../runs/SHORT_1D_RUN.md`): for a brief
     whose `side` is "short only", every strategy component's transforms end with `clip` `max` 0; for "long only", `clip`
     `min` 0; the combined forecast is a weighted mean of the components, so it keeps the side. Any other side adds
     nothing. The plan says so in a `Side:` line. Why: on brief 029 (short only) the 13 books sold only because their
     components happened never to go below 0 before being negated; only 2 of 13 configs capped the forecast. Proof: a
     short-only plan of `short_1d_run` rerun with the cap gives the same 288 summary files, and the bot's validator
     accepts the capped configs.
10. **Criterion** (plan only): horizon (bars: the idea's horizon in real time divided by the bar size; operator, 2026-11-15), main measure, supporting check (or none), confirm (with its number), reject, inconclusive (with the minimum count). The supporting check is part of the decision: confirmed needs the main measure to confirm and the check to pass (operator, 2026-11-14).
   - For: the result that confirms or rejects, fixed before the data.
   - Used by: step 5.
   - Without it: any result can be read as a success.

**Two more outputs:**

11. **The index line** (`INDEX.md`): `<plan id>: plan (fit: exact|adapted) [data]`, or `<plan id>: untestable|missing-components: <reason, first words> [data]`.
12. **The wish-list block** (`COMPONENT_WISHLIST.md`, missing-components only): `## <plan id>`, then one line per component: its short name, what it computes, from which bar columns, how its value grows, and which part of the idea it measures.
    - For: the components to add to the engine, with the ideas waiting for them.
    - Used by: the operator, to decide what to build.
    - Without it: missing components are lost in the plans.

## Storage and naming
```
03_test_plan/
  card.md                      this card
  helper/
    system_prompt.md           the helper's instructions
    make_test_plan.py          one closed-book call; checks the answer; saves the plan, its config, its index line, its wish block
    forecast_scale.py          the forecast's measured scale (--scale measured): the only part of step 3 that reads market data
    check_plans.py             code checks on saved plans, for the readings
    reference/                 trimmed copies of the strategy config guide and the component catalogue
  plans/                       created by the helper when it runs (default; none today):
    INDEX.md                   one line per plan
    COMPONENT_WISHLIST.md      one block per missing-components plan
    REVIEW.md                  the review of a real run (not written by the helper)
    run_log*.txt               the logs of real runs (not written by the helper)
    NNN-KK_short-name_<bar>.md one test plan per idea and bar size
    NNN-KK_short-name_<bar>_config.json   its config (plans only)
    NNN-KK_short-name_<bar>_category.json the idea's category, written by code from the config (plans only; since
                                          2026-11-30, `common/idea_category_record.md`)
    NNN-KK_short-name_<bar>_scale.json    the forecast's measured scale (plans made with --scale measured; F9,
                                          2026-12-07)
  validation/reading.md        the reading of the exercise that validated this card
  NAME_run/                    the plans of named runs (127 today, e.g. full_data_run/)
```

## The AI
**Closed book**, as in steps 1 and 2: one call per idea. The two trimmed references are in the system prompt; the idea, its brief and the data are in the request.

**The references** are trimmed copies of the originals (`strategy-research/docs/COMPONENT_CATALOG.md`; no guide is there today; the earlier guide is `trading-bot/DOC/old_STRATEGY_CONFIG_GUIDE.md`). Everything that does not help write a config was removed:
- pipeline stages and decision numbers;
- the block manifest and the block combiner;
- the campaign sizing block.

Three passages were aligned with this card: regimes only when the idea is a condition, and `standardise` sets the scale, never `vol_target`. The copies must be refreshed by hand when the originals change; the components step edits the catalogue copy in place (`lib.CATALOGUE`).

**Checks in code** (`make_test_plan.py`). It refuses only a major deviation:
- a fidelity line missing, or one without kept, adapted or replaced;
- a verdict transfer without yes or no;
- an outcome that is not one of the three;
- a fidelity that contradicts the outcome: a plan with a replaced part or a "no" transfer, or a refusal with neither;
- for a plan:
  - an unreadable config;
  - a config without `regime_detector` or `strategies`;
  - a class or param the catalogue does not list;
  - a missing forecast, horizon, main measure, confirm or reject;
- for a refusal: no reason; for missing-components: no component line;
- a field over 300 words.

Up to three attempts. The script tells the model the data's windows (from the fold, no dates), and that warm-up bars are loaded before each window.

**Model.** Opus. In exercises 1 and 2, sonnet twice changed the idea's side and wrote "clearly" where a number was needed.

**Cost.** The references are most of the input. They sit in the system prompt, so they come from the model's cache once a call has been made in the last hour: 0.01 to 0.08 USD per idea. A call with a cold cache costs about 0.26.

**Prompt**: `helper/system_prompt.md`.

## Quality criteria on the test plan
- **Fidelity is filled, and it is honest:** each part's status matches what the config does, and the verdict transfer answers both questions.
- **The outcome follows from the fidelity.** A plan has no replaced part and a "yes" transfer.
  - Untestable only for what the config's logic cannot hold.
  - Missing-components only when the data is in what a strategy reads, and the catalogue's combinations were tried.
- **A refusal's reason** names what is missing. A wish block describes a component that could be built from the bars.
- **For a plan:**
  - the forecast says in plain words what the config computes;
  - the config follows the hard rules, takes the idea's side, and uses settings from the brief, else the single most common convention;
  - the criterion has one horizon in bars, one main measure and at most one supporting check, the evidence as a number, and overlapping returns counted once;
  - a reject needs evidence as strong as a confirm, in the other direction (if t ≥ 2 confirms, t ≤ -2 rejects). An estimate merely on the wrong side of zero is inconclusive. Found by step 5: six "rejected" verdicts rested on t between -0.52 and +0.24;
  - a result near zero is never a reject, even when the brief says "no difference" means wrong: it is inconclusive. Found by the runs after symmetric criteria (002-03 daily, 001-02 hourly);
  - holding is the coin's mean return over all the test's windows, never over a single window, which shares the bars that set the forecast. Found by the full-data run: a per-window mean gives t = -2.60 on random walks;
  - a rare extreme carries a position close to zero away from the extreme (the strongest graded dead zone). Found by the hourly run: the RSI-extreme books held a position on half the bars;
  - its minimum counts are counts the data's windows can give;
  - confirm, reject and inconclusive cover every result.

## Fixed inputs for the iterations
From step 2 (exercise 3, opus, and exercise 4 for 003-07), with their briefs:

| Idea | Case |
|---|---|
| `001-01` RSI high, then reversal | plan; a rare extreme; a short side |
| `001-03` RSI high, then continuation | plan; the same situation, the other answer |
| `002-01` up-cross, then drift | plan; a steady relation; the default data |
| `002-05` cross-to-cross span | plan; a state |
| `003-01` low-volume up move reverts | plan; a condition, so a regime is allowed |
| `004-01` altcoins follow bitcoin | untestable: one named coin's bars (bitcoin), which a strategy does not read |
| `005-01` to `005-06` RSI divergence | missing-components: RSI at an earlier high or low |
| `003-07` quiet-hours moves revert | missing-components: the bar's hour |

## Variants compared
- **Exercises 1 and 2:** opus and sonnet. Opus was kept.
- **Exercise 3:** the plan in two calls (plan in words, then config). The config differed from the plan in 5 of 5 cases, so one call was kept.
- **Exercises 4 to 6:** the exact forecast first, the data's windows, one main measure, the evidence as a number, the settings rule.
- **Exercises 7 to 12:** "not close" lines, then the final helper.
- **Exercises 13 and 14:** the fidelity rule and the three outcomes, replacing the two lines of exercises 7 to 12, which named single cases. Right outcomes, but long lines.
- **Exercises 15 and 16:** one line asking for short lines. Fidelity lines about 40 % shorter.
- **Exercises 17 and 18:** symmetric criteria: a reject needs t ≤ -2 against the idea (or its mirror). 5 of 5 rejects, twice.
- **Exercises 19 and 20:** extremes held near zero away from the extreme (works); "no difference" rejects as an equivalence test (its band varied between runs: dropped).
- **Exercises 21 and 22:** a result near zero is never a reject. Both fixes hold twice; 003-07's fidelity drops part of the idea, twice.
- **Exercises 23 and 24:** each part stated in the idea's own words. The dropped part is now visible, but one plan per run still calls a replacement "adapted".
- **Exercises 25 and 26:** the prompt's list of adaptations closed, as in this card. Same outcomes twice, every adaptation one of the three.
- **Exercises 27 and 28:** holding is the coin's mean over all the test's windows; the new default data. Same outcomes twice.

Each exercise has its reading.

## Who judges the output
The operator: "if this test confirms, would I believe the idea; if it rejects, would I drop it?". Code checks the shape, the names and the agreement between fidelity and outcome. Each exercise has a one-page reading against the criteria.

## Done when
On two exercises in a row, on the fixed inputs, every plan meets every criterion. Status: met by exercises 27 and 28 (`validation/reading.md`).

## Open
- **A pattern the engine refuses.** In step 4, volume plans could not run (five in the first run, 003-01 and 003-02 in the current one): their regime detector is a veto on a constant (`BuyAndHoldStrategy` with `volume_filter`), with the default regime flat. The engine stops at its warm-up check. The cause is under investigation by another agent.
- **For step 2:** 002-01 (after the cross) and 002-05 (from cross to cross) become the same forecast in this vessel; only their horizon and measure differ.
- **The default data** was BTC/USDT, 1d, fold A until exercise 26: 2 years, where t = 2 needs an annual Sharpe of about 1.4. It is now 6 coins and folds A to D (about 8 years).

## What this step does not do
It does not run the test, judge a result, or build a missing component. With `--scale measured` it reads the plan's
research data to size the forecast, never a result.
