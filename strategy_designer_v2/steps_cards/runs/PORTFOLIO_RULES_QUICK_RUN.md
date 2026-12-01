# Quick calculation: the portfolio on one generation of strategies, rules 3 and 4 changed

Date: 2026-12-01 (asked by the operator in conversation). Files: `portfolio_rules_quick/`. Nothing published; no
backtest, no model call; the workflow's code untouched (the rules are varied in the script).
Run from a checkout of branch `replay-followup` (it holds the 25 common records of the replay and the readers on the
record's columns); `rules.py` names that checkout's path.

## Purpose
The 133 candidates mix two generations: 36 name a market and were backtested under the old state (3 of them in v6);
the replay's 25 were made under the regime in force. Questions: (1) what is the portfolio on one generation only
(the 97 naming no market + the 25)? (2) what do the operator's two rule changes give: rule 3 (one per family)
dropped; rule 4's correlation on the days of the shared boxes' regimes, at which bar? (3) by curiosity: the 25 alone.

## Expected outcomes (written before each result)
| # | Outcome | Meaning |
|---|---|---|
| 1 | One generation about as good as v6 | the old-state strategies were not carrying the portfolio |
| 2 | Clearly worse | the 3 old-state strategies in v6 did real work |
| 3 | The 25 alone: sound (Sharpe well above holding's 1.06) | regime strategies can carry a portfolio |
| 4 | The 25 alone: earn in rising and choppy markets, lose in falling ones | no working strategy for falling markets |

## Method
`up.cells` (rules 1 and 2 unchanged) on each set; rule 3 on or off; rule 4 in brief order, the correlation of two
books' daily returns (mean over coins) either on every day or on the coin-days whose regime is one of the boxes the
two share; at least 365 days in common; bars 0.5 to 0.8; rule 5 unchanged; `up.measure` on calendar days, the 25
coins, 3,864 days; weak windows by `analyse_portfolio`. Why this cannot leak: finished records read after the fact.

## Reading
**Today's rules, three sets** (outcome 1):
| | 133 (today) | the 97 naming no market | the 97 + the 25 |
|---|---|---|---|
| Kept | 11 | 9 | 14 |
| Weights' sum | 1.33 | 1.20 | 2.38 |
| Sharpe | 1.90 | 1.84 | 1.92 |
| Yearly; worst fall | +15.5 %; 7.5 % | +16.6 %; 8.4 % | +21.2 %; 12.6 % |
| Calmar | 2.06 | 1.97 | 1.68 |
| Yearly at a 20 % fall | +46.3 % | +43.8 % | +35.8 % |
| Weak windows | w18 w28 w30 w32 | + w21 w31 | w18 w21 w28 w30 w31 |

**The 97 + the 25 (122 candidates, 119 admitted by rule 2), the rules varied:**
| Rules | Kept (new) | Weights | Sharpe | Yearly | Worst fall | Calmar | At a 20 % fall | Weak windows |
|---|---|---|---|---|---|---|---|---|
| today's | 14 (5) | 2.38 | 1.92 | +21.2 % | 12.6 % | 1.68 | +35.8 % | 5 |
| no rule 3; rule 4 all days, 0.5 | 17 (4) | 2.03 | 1.98 | +17.6 % | 9.6 % | 1.83 | +40.4 % | 6 |
| no rule 3; shared days, 0.5 | 14 (2) | 1.95 | 2.06 | +18.2 % | 8.9 % | 2.05 | +45.8 % | 3 |
| no rule 3; shared days, 0.6 | 19 (3) | 1.96 | 2.07 | +18.4 % | 7.3 % | 2.52 | +59.8 % | 7 |
| no rule 3; shared days, 0.7 | 32 (5) | 1.92 | 1.94 | +20.0 % | 9.3 % | 2.16 | +49.0 % | 10 |
| no rule 3; shared days, 0.8 | 44 (8) | 1.90 | 1.93 | +27.3 % | 11.5 % | 2.38 | +52.9 % | 11 |
Pairs sharing a box: 5,778; at or above 0.5: 2,804 on all days, 3,313 on shared days; median on shared days 0.58.

**The 25 alone (23 admitted)** (outcome 3; partly 4: the direction stays falling calm, long):
| Rules | Kept | Weights | Sharpe | Yearly | Worst fall | Calmar | At a 20 % fall | Weak windows |
|---|---|---|---|---|---|---|---|---|
| today's | 7 | 4.00 | 1.82 | +22.4 % | 12.7 % | 1.76 | +37.5 % | 9 |
| no rule 3; shared days, 0.5 | 6 | 5.00 | 1.77 | +31.1 % | 13.9 % | 2.25 | +47.5 % | 7 |
| no rule 3; shared days, 0.6 | 7 | 5.00 | 1.86 | +34.1 % | 13.7 % | 2.48 | +53.3 % | 10 |
| no rule 3; shared days, 0.7 | 8 | 5.00 | 1.88 | +34.7 % | 13.2 % | 2.62 | +56.7 % | 10 |
| no rule 3; shared days, 0.8 | 9 | 5.00 | 1.87 | +33.0 % | 13.6 % | 2.42 | +51.8 % | 10 |
Pairs sharing a box: 86; median correlation on shared days 0.76.

## Step back
- Removing the old-state strategies costs little (Calmar 2.06 to 1.97).
- The two rule changes together turn "the 25 do not help" (+35.8 % at a 20 % fall) into "as good as v6 or better"
  (+45.8 % to +59.8 %): the rules, not the strategies, held the result back.
- No bar wins on every count: the return at equal risk is highest at 0.6, the weak windows fewest at 0.5; above 0.6
  the portfolio keeps many more books and has more weak windows. A bar picked from this table is picked from results.
- Untested: the same on the unseen coins; the admission by the 25-coin answers (parked); a weak window is flagged by
  small margins (several at 0 to +1 %).
