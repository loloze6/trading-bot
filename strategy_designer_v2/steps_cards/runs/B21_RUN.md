# B21 (2026-11-30): what do our tested ideas watch? (written before the census)

**The operator (topic 57, 2026-11-29):** "The idea categories: are we mostly focusing on one category of components
(e.g. bar variation ones) while forgetting others (e.g. volume oriented, divergence ones...). The 'category' notion
should get a business definition and be standardized, and side notions might be needed, e.g. 'watched notion' with:
close price, volume, trade books. E.g. complexity: from a simple bar variation to complex machine learning
components." Go given 2026-11-30. No model call, no backtest, no price file.

## Purpose
One question: **are the ideas we have tested so far spread over what the market shows, or do they all look at the
same thing in the same way?**

Why: the next run writes new ideas per regime. If the past ideas all read the close and bet on the same mechanism,
"nothing pays in a falling market" may say more about where we looked than about the market (topic 57, the aspect
"the idea's category").

## Method
- **The definitions** (proposed, not in force): `common/idea_category.md`: the watched notion, the mechanism, the
  complexity, and the rule that gives each to a component, then to an idea.
- **The classing** (`topics/57_review/b21/components.csv`): every one of the bot's 146 component classes, by hand,
  from its docstring and its catalogue row (`03_test_plan/helper/reference/component_catalogue.md`): the columns it
  reads, its reading, the direction of the move its value grows with, its complexity, one line of why. Its use counts
  (strategy configs, regime-detector configs) are read from the plans.
- **The census** (`topics/57_review/b21/census.py`, run once, no model call): the ideas are those with a backtest
  record (`04_backtest/<run>/backtests/<id>/`) and a step 5 verdict (`05_verification/<run>/verdicts/<id>/result.json`),
  every run folder. An idea's category is read from its config's strategy components (the regime detector's
  components left out, counted apart). Confirmed = the step 5 status "confirmed" on the idea's own record; paying =
  confirmed and step 6 "profitable enough" on that record. The common record (25 coins, where it exists) is shown
  beside, not used to class.
- Fixed before any count is read: the 2 % line for "almost absent"; the grouping by night (`nightN_*` runs; every other
  run folder in "other runs"); an idea counts once in each notion and each mechanism it holds; the exclusive
  combination (the set of notions, the set of mechanisms) is shown too, so the shares add up to 100 %.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| C1 | Concentrated: one watched notion **and** one mechanism family hold most of the ideas | over 60 % of ideas read the close alone, and continuation or reversal holds over 60 % | the search has looked at one thing; the next briefs should be asked for the absent notions and mechanisms, and the missing components built first |
| C2 | Spread: no notion beyond the close and no mechanism holds over 60 % | the shares | the category is not where the falling years fail; look at another aspect (the time scale, one coin against the market) |
| C3 | Concentrated on the notion, spread on the mechanism (or the reverse) | the shares | the search varies its reasoning over one kind of data (or the reverse): the brief should name the notion to watch |
| C4 | Whatever the spread, some notions are read by no idea because the bot has no component (other coins, the order book, funding, data from outside) | the absent list | a data question, not a search question: a topic card per notion, for the operator |

## Not in scope
- How each idea was reasoned from its brief (the operator's second aspect: the path from a thesis to an idea). It
  needs the briefs read one by one; not measured here.
- Whether a category confirms more often **because** of its category: the counts are small and the runs differ in
  their themes, coins and data use; the share confirmed is shown, not tested.

## During the run
- One run folder skipped: `paying_rerun_run` (35 ideas with a verdict and no config of their own in that run).
- 1 idea reads nothing (a constant only); it is counted under "none".

## Reading
(2026-11-30, about 16:00 Paris; `topics/57_review/b21/census.md`, `ideas.csv`, `components.csv`)

**Outcome: C1 and C4.** By the line written before (continuation or reversal over 60 %, the close alone over 60 %):
the close alone 69.7 %, a bet on the sign of a past price move only 81.9 %. Read strictly (one mechanism alone over
60 %), the mechanism side is under the line (continuation 46.7 %, reversal 40.5 %), which would be C3; both are
stated. Counts:

| What | Ideas (of 1,474) | Share | Paying (own record / common) |
|---|---|---|---|
| read the close | 1,354 | 91.9 % | 134 / 64 |
| read the close **only** | 1,028 | 69.7 % | 104 / 51 |
| read the bar's shape (open, high, low) | 309 | 21.0 % | 34 / 20 |
| read the volume | 160 | 10.9 % | 10 / 4 |
| read the calendar, funding, trades or the order book, other coins, outside data (in their strategy) | 0 | 0 % | |
| bet only on a past move going on or coming back (continuation, reversal or both) | 1,207 | 81.9 % | 122 / 59 |
| breakout | 29 | 2.0 % | 5 / 1 |
| volatility (calm or wide bars, no direction) | 109 | 7.4 % | 14 / 10 |
| volume (activity, no direction) | 86 | 5.8 % | 6 / 3 |
| support and resistance, trend strength, divergence | 12, 6, 2 | 0.8, 0.4, 0.1 % | 0 / 0 |
| one reading / a combination / a fitted model | 1,154 / 296 / 23 | 78.3 / 20.1 / 1.6 % | 114 / 32 / 0 (common 63 / 10 / 1) |

- **The same every night:** the close is read by 86 to 98 % of each night's ideas; the volume by 0 to 23 %; breakouts
  appear only in night 3 (17 %) and night 7 (3 %).
- **Absent:** no idea's strategy reads the calendar, funding, trades or the order book, other coins, or outside data;
  calendar and positioning are mechanisms with no idea; breakout, support and resistance, trend strength, divergence
  and a fitted model are each under 2 %. 41 of the 146 components were never used by an idea's strategy, among them
  every funding, Fear and Greed and large-trades component, the MACD, Keltner, ADX, upper wick and R-squared ones.
- **A fault of the proposed rule, found by the census:** 158 ideas (10.7 %, mostly the weekend, Monday, settlement and
  hourly runs) hold their calendar condition in the regime detector, because before B23 the detector held the idea's
  situation. The rule "the detector's components are left out" hides them: the calendar was watched, by about 11 % of
  the ideas, through the detector. The rule should read: the detector's components count as the idea's, except
  those that compute the regime (`regime.md`). Not changed here: the operator decides the definition.
- **Shown, not tested** (the runs differ in theme, coins and data use): paying on the common record, continuation
  55 of 688 (8.0 %) against reversal 7 of 597 (1.2 %); volatility 10 of 109 (9.2 %); the bar's shape alone 7 of 50.
- **Untested:** the classing is one person's (the "two people class it the same" check was not made); a component's
  direction is read from its formula, by hand, for 146 classes; whether the bot's data holds funding or Fear and Greed
  values for the backtest's coins and years: I do not know.

**Step back: what does it show, and what one change would a practitioner make?** Our ideas differ mostly by which
window of closes they read and which sign they bet: four in five are "a past move goes on" or "comes back". Other
families of trading practice (breakouts, volume, levels, volatility, calendar, positioning) were barely tried, and the
data beyond the coin's own bars was never read. So "nothing pays in a falling market" was tested mostly with one kind
of idea. The one change: when the next run writes ideas per regime, the brief names the watched notion and the
mechanism it asks for, from `common/idea_category.md`, aimed at the empty cells (the bar's shape, the volume,
breakouts, volatility; the calendar), and step 2 is asked to cover them. The data notions (funding, the market, the
order book) are a separate question, one topic card each, for the operator. Before that: the operator's review of the
definitions (and the detector rule above). Added to `topics/NEXT_STEPS.md` (B21).
