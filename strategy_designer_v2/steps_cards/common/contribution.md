# Contribution: what each strategy brings to the portfolio's result

(Shared definition. **Status: in force since 2026-11-30 (topic 59, B24; built, `runs/B24_BUILD_RUN.md`; awaiting the
designer's proof).** The calculation: `orchestration/portfolio_analysis/helper/analyse_portfolio.py`, `contributions`. It makes
standard the calculation `runs/WEAK_YEARS_RUN.md` made once by hand (a profile's contribution to the year: "the
contributions add up to the year"). Read by the portfolio's analysis (`orchestration/portfolio_analysis/card.md`,
proposed).)

## Business objective, one question
**Which strategies, in which kind of market and of which kind of idea, made the portfolio's result, so that its parts
add up to the whole?**

## What a contribution is
**A strategy's contribution is the part of the portfolio's return that its positions earned: its weight times its
return, coin-day by coin-day, as the portfolio itself counts it.** This is **performance attribution** in its plain,
arithmetic form (the contribution to return of a holding: weight x return). The contributions of every coin-day add
up exactly to the portfolio's daily return, so they can be summed by any grouping that puts each coin-day in exactly one
group.

## The calculation
The portfolio's daily return (`orchestration/combine/card.md`, rule 6):
r_p(d) = (1 / N_d) x sum over coins c, sum over strategies s of w_s x r_s,c(d)
where w_s is the strategy's weight in the version, r_s,c(d) its return on coin c on day d (its common record's value
after the day's last bar against the day before, inside a window; after costs), and N_d the number of coins with a
portfolio return that day (a **coin-day of the portfolio**: at least one strategy has a return, `combine/card.md`).
- **The contribution of strategy s on coin c, day d:** w_s x r_s,c(d) / N_d. Summed over s and c, it is r_p(d), to the
  float.
- **Its box** (`regime.md`, a box): the coin's regime **at the previous day's close** and the **side of the strategy's
  position held at that close**: the position that earned the day's return, in the market it was taken in (the same
  pairing as the box reader, `combine/helper/boxes.py`, and the regime's measures). More groups keep the sum exact:
  **no box** (no regime that day: regime not ready or regime unknown, below) and **no position at the close** (a book on 4-hour or hourly bars that
  entered during the day; a side changed during the day is counted under the side held at the previous close: a
  stated limit).
- **No box: regime not ready or regime unknown** (the operator, 2026-12-04; `runs/NIGHT_TEST_ENTRY_DAY_BOX_RUN.md`, (a);
  the words of `regime.md`): a coin-day in no box is **regime not ready** when the coin's price history at the previous close, in the price file of the record's bar
  size, is shorter than the regime's full history (475 days: the agitation's 90 + 1 + 365 + 20 - 1, `regime.md`; it
  covers the trend's 220): it does not recur live once the coin has its history; **regime unknown** otherwise (the
  coin has the history and the agitation has not settled). Reporting only: two
  groups in place of one, the sums unchanged, no rule reads them (v8: 32.9 and 34.4 points of 67.3).
- **Its category:** the strategy's idea's category (`idea_category.md`; recorded as `idea_category_record.md`
  holds it). For questions 1 and 2 the value is the idea's **exclusive combination** ("trend + seasonality" is one
  value), so every coin-day is in one group and the sum is exact. Questions 3 to 5 have one value per idea.
- **Its period:** the window the day is in (`period.md`).
- **Summed** over any grouping (period, box, category, a strategy, or their crossings): the sum of the coin-day
  contributions in it. The groups of one grouping add up to the portfolio's sum of daily returns.

## Compounding: what adds up and what does not
- Contributions add up to the **sum of the daily returns** (the arithmetic return), exactly. That is also the basis
  of the workflow's Sharpe (a mean of daily returns, `measures.md`).
- They do **not** add up to the **chained return** (`period.md`, the window's return): the difference is the
  compounding, the returns earned on earlier returns. It is shown, never spread: **gap = chained return - sum of daily
  returns**, per window and for the whole period. On daily returns of the size the portfolio has (a mean of about
  0.05 % a day, v6), the gap is small inside a window and large over ten years.
- The standard ways to make contributions add up to the chained return are **linking methods** (Carino, Menchero,
  GRAP): each day's contribution is scaled by a factor. Not adopted (the simplest version first): proposed if a
  reading shows the gap matters.

## Its measures beside it, for every group (information)
The contribution (sum, in percentage points); the number of strategies with a contribution in it; the share of the
portfolio's coin-days on which one of them held a position at the previous close in the group (a coin-day can be in
several groups, one per strategy; 0 for "no position at the close"). Beside the boxes: **holding's mean daily return
by the coin's regime at the previous close** on the portfolio's coin-days (was there money to take there?), in the
weak windows and in the others.
**The compounding gap is not linked** (the operator, 2026-11-30: the simple sum; the gap shown).

**Why this cannot leak:** it reads finished records after the fact; a coin-day's box uses the regime known at the
previous close. No strategy's decision reads it.

## What this definition does not do
It does not say why a strategy earned (its idea does), nor share a cost or a weight between strategies: the costs are
each record's own, the weights the version's.
