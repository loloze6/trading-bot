# Box pieces (2026-12-02): each strategy cut into one piece per box, the pieces competing under the portfolio's rules, tested across time (written before the numbers)

Operator's idea (2026-12-02). A picture: readings of finished records (v7's 122 candidates, their common records); no
backtest, no model call; the workflow's code and cards unchanged; nothing written in `orchestration/combine/portfolios/`
or `orchestration/portfolio_analysis/`. Script and outputs: `topics/57_review/box_pieces/`.

## The words (business first)
- **A box** (as in `common/regime.md`): the coin's regime at the previous close (the one reader, `boxes.day_regimes`,
  through `analyse_portfolio.book_coin_days`) x the side of the position held at that close (long, short).
- **Unknown regime: its own box** ("unknown long", "unknown short"). Why: the pieces of a strategy must add up to the
  whole strategy (all its pieces admitted = the strategy itself, as in the base); leaving unknown days out would make the
  piece portfolio differ from the base by something other than the piece rule. Option B made the same choice, so the
  two stay comparable. (`regime.md` keeps unknown days out of a strategy's *presence* shares, rule 1; a piece is not a
  presence share.) Its share of the held days is shown.
- **A piece:** one strategy in one box. **What it trades:** the strategy's own positions, only on the coin-days whose
  box is the piece's box. **Its return on a coin-day:** the strategy's return that coin-day when the coin-day is in the
  piece's box, 0 otherwise (the coin-day stays counted, as a flat day). **An approximation:** the trades are not
  re-simulated (costs of entering and leaving at the box's edges are not counted again; a position opened in one box
  and held into another is cut at the edge as if it could be).
- **Every box is a piece** (rule 1's 10 % is not applied): the idea is that each box competes on its own; a piece with
  few days simply has a noisy past. How many admitted pieces hold under 10 % of their strategy's held days is shown.
- **Rules applied to pieces** (as in force, read on the choice period):
  - admission (rule 2): its strategy's step 5 confirmed on its common record ("proven real", 101 of 122) and the
    piece's mean return on its held coin-days of the choice period above 0; a piece with no day there is not admitted;
  - rule 4: pieces sharing a box, in brief order (the strategy's `made_utc`, then key); a piece enters unless its
    correlation in size with a piece already in that box, on the days of the box (coin-days whose regime is the box's
    regime, `regime.md` "the days of a shared box", the daily mean over coins), is at least 0.6 with at least 365 such
    days in common; two pieces of one strategy never share a box;
  - rule 5: each piece at 1 / the number of pieces admitted in its box.
  - the portfolio (rule 6): coin by coin the weighted sum of the pieces' returns, then the mean over the coins of the day.

## Purpose
Does letting each strategy be used only in the boxes where it wins, by competition inside each box, beat whole
strategies when every choice is read on 2016-2021 (windows 1 to 18) and the result on 2022 onwards (windows 19 to 32,
1,690 days, the 25 portfolio coins)? Compared with: the base "proven real" (whole strategies, rules as in force),
option A read on 2016-2021 (Sharpe 1.37, +40.4 % at a 20 % worst fall, beats the base in 10 of 14 windows) and
option B (1.19, +24.1 %, 3 of 14) (`BOX_RULES_TIME_TEST_RUN.md`). For information only (not a fair test): the same
pieces chosen on all 32 windows.

## Expected outcomes (written before any number)
| # | Outcome | Meaning |
|---|---|---|
| P1 | The pieces lose to the base on 2022+ (beat it in at most 7 of 14 windows), close to option B | a strategy's past result in one box is noise: cutting by box removes good days with the bad, as B did |
| P2 | The pieces beat the base (8+ of 14) but not option A | competition inside a box helps a little; judging whole strategies box by box (A) stays better |
| P3 | The pieces beat option A on 2022+ (Sharpe and yearly at a 20 % fall) | competing within a box picks real specialists |
My expectation: P1. Option B already showed that a strategy's past result per box does not carry to 2022+; the pieces
add rule 4 and 1/n weights inside a box, which do not cure a noisy admission, and the all-window version will look
much better than the fair one (the gap measures how much is chosen on the answers).
