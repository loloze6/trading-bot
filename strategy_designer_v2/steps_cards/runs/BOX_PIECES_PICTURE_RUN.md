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

## Reading (2022 onwards, windows 19 to 32, 1,690 days, 25 coins; `topics/57_review/box_pieces/results.json`)
The script reproduces the earlier run's base, A and B to the digit.

| Portfolio | Sharpe | Yearly | Worst fall | Yearly at a 20 % fall | Beats the base, of 14 (luck) | Falling-market windows* | Other windows* |
|---|---|---|---|---|---|---|---|
| Proven real (base) | 1.29 | +9.3 % | 7.0 % | +28.9 % | - | +0.5 % | +21.8 % |
| Option B | 1.19 | +8.4 % | 7.4 % | +24.1 % | 3 (99 %) | -0.7 % | +20.1 % |
| Option A, read on 2016-2021 | 1.37 | +12.0 % | 6.5 % | +40.4 % | 10 (9 %) | +2.0 % | +28.2 % |
| **Pieces, chosen on 2016-2021 (fair)** | **0.88** | **+6.6 %** | **7.4 %** | **+18.4 %** | **4 (97 %)** | **+2.1 %** | **+11.7 %** |
| Pieces, chosen on all 32 windows (not fair: saw 2022+) | 1.76 | +11.2 % | 4.1 % | +65.6 % | 11 (3 %) | +9.9 % | +32.7 % |
*Mean return per window at equal risk (each portfolio scaled to a 20 % worst fall on 2022+). Falling-market windows:
holding the coins lost more than 10 % (8 of 14: windows 19, 20, 21, 23, 26, 28, 30, 31).

**Outcome: P1.** The fair pieces lose to the base (4 of 14 windows) and do worse than option B. Chosen on all windows
they look best of all (Sharpe 1.76, +65.6 % at a 20 % fall): the gap between 0.88 and 1.76 is what was chosen on
the answers.

The pieces, chosen on 2016-2021:
| | Count |
|---|---|
| Candidate pieces (101 strategies x their boxes with days) | 769 |
| Earning in their box (admitted) | 679 |
| Left out by rule 4 (related to a piece already in the box) | 449 |
| Kept | 230, from 96 strategies |
| Strategies used in one box only | 54 |
| Strategies with all their pieces kept | 4 |
| Kept pieces holding under 10 % of their strategy's held days | 164 |
| Unknown regime, share of held coin-days on 2022+ | 25 % |

By box: long boxes keep 12 to 21 pieces each, short boxes 2 to 7. The exception is **falling agitated long: 86 kept of
86**. The regime "falling agitated" has only about 320 days in 2016-2021, under rule 4's 365, so no two pieces could
be compared and all were kept at 1/86 each. This follows from the rule; nobody chose it.

Does a piece's past result carry? Of the 769 pieces, 679 earned on 2016-2021: 550 of them also earned on 2022+ (81 %),
129 lost. Of the 90 that lost, 53 earned on 2022+ (59 %). The rank correlation of before and after is 0.25: a weak
link. Most pieces earn in both periods whatever they did before.

## Step back
- What it shows: the pieces do not lose through admission. Admission removed only 90 of 769 pieces. They lose through
  what comes after: rule 4, read box by box in brief order, removes 449 of the 679 earning pieces. Each box ends up
  holding the 12 to 21 first-made pieces instead of the 101 strategies the base averages over. So most strategies are
  used in one or two boxes (54 in one only) because an earlier piece was in the way, not because they won there. The
  idea of "real specialists" does not appear: in falling markets the pieces do slightly better (+2.1 % against
  +0.5 %), elsewhere much worse (+11.7 % against +21.8 %).
- One change a practitioner would make: **stop cutting strategies by box; keep option A** (whole strategies, each
  required to earn in every box it trades in). It is the only box rule that holds across time (10 of 14). A box's past
  result is a weak guide (rank correlation 0.25), and the piece version turns rule 4 into a pruning that throws away
  diversification.
- Not concluded (a dead end means step back): the piece failure is measured with rule 4 applied per box. The next
  aspect to measure, if the operator wants to keep the idea: the same pieces with admission only (every earning piece
  at 1 / n in its box, no rule 4). That would separate "the per-box past is noise" from "rule 4 per box prunes too much".

## Untested
- Trades re-simulated per box (costs at box edges; positions cut mid-trade): here only an approximation.
- Pieces without rule 4 (above); with rule 1's 10 % applied; with unknown days left out (25 % of the held days, a large
  share).
- Another split date than 2021/2022; the final coins (not used, as required); the sealed holdout (never opened).
