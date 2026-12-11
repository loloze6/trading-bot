# Reasoning campaign r4check_20261211: report

- Stopped: the turns: 3 turns done, --turns 3.
- Turns: 3; step calls: 13; cost: 2.10 USD.
- Portfolio: the live portfolio (default).
- It changes nothing that trades: the changes below go to the operator.

## The hypotheses

| Id | Parent | Aspect | Status | Tests (verdict, challenge) | Statement | Latest reading |
|---|---|---|---|---|---|---|
| H001 | - | regime | rejected | H001: comparison, rejected, keep | A long strategy that is active when a coin is labelled rising calm at the previous close could strengthen the portfolio: on those days the portfolio is mostly flat while holding the same coins compounded strongly, so money is left on the table that no held strategy takes. | E1 not met. Before 2022, holding is above 0 and the portfolio below holding in 4 of 6 years (2016, 2017, 2020, 2021), and 4/6 = 2/3, so that part holds. From 2022 the same holds in only 2 of 5 years (2023, 2024), and 0.4 is under 2/3, so the rule fails. The result gives per-year p only (all 1.0), not a p across all years; E1 fails without it. E2 met. From 2022, the portfolio is below holding in 2 of 5 years, which is at most half. Holding's chained return is negative in 3 of 5 years (2022 −0.540, 2025 −0.274, 2026 −0.166), which is at least half. E3 not met, because E2 is met. What the result shows. Rising calm covers 1739 coin-days and 41 episodes: 873 days and 22 episodes before 2022, 866 days and 19 episodes from 2022. The portfolio's return is near zero in every year (−0.045 to +0.41). So the gap is mostly holding's own return. From 2022, the five yearly differences sum to −1.68. One year carries that sum: 2023, with −2.51 over 353 days and 4 episodes. Without 2023 the sum is +0.83. The money left on the table from 2022 is one year, not a recurring state. What it does not show. The tool cannot filter on flat days, so the hypothesis's next-day mean on flat coin-days and its 41-episode sign count are untested. The cases are years: 5 from 2022, each holding 3 to 5 episodes. This is one labelling setting, with no random-entry baseline. |
| H002 | - | regime | open | none yet | When a coin is labelled rising agitated, the portfolio is often flat and captures only a fraction of the rise when long, so a strategy built for agitated uptrends (volatility breakouts that ride the move) could fill a gap the calm-trend strategies leave. | - |
| H003 | - | regime | open | none yet | When the whole market is labelled rising from 2022, holding the coins lost money and so did the portfolio, so a strategy that fades rises already labelled at the previous close (exhaustion, short or flat) could earn where the portfolio now loses. | - |
| H004 | - | market | open | H004: comparison, rejected, reopen | From 2022 the same coins lost heavily in several years while the portfolio stayed near zero, so a short-side strategy for broad declines could take money the long-heavy book leaves untaken, provided the declines are many and spread out, not one crash. | E1 not met. Its first condition needs at least 3 window cells at -10% or less of holding return in each year. 2022 has 3: w19 -44.0%, w20 -45.5%, w21 -29.3%. 2025 has 2: w28 -35.0%, w30 -41.3%; w29 is +26.0%. 2026 has 1: w31 -25.4%; w32 is +0.8%. The second condition does not decide anything once the first fails. Its sums are 2022 0.449+0.495+0.265 = 121 points, 2025 0.354+0.325 = 68 points, 2026 23 points. E2 met: 2 of the 3 years (2025 and 2026) have 2 or fewer such cells. E3 not met, because E2 is met. What the result shows: in 2025 and 2026 the basket's loss sits in 2 or fewer windows of about four months, each one episode. Only 2022 has a fall spread over its whole year. Across 2022 to 2026 there are 14 windows: 8 fell by 10% or more and 4 rose by 26% to 108%. In the 8 falling windows the portfolio stayed between -9% and +4%. In the 4 rising windows it trailed holding by 17 to 71 points. What the result does not show: a window lasts about 120 days, so a year can hold at most 3 down cells. The rule counts windows, not separate falls, and several short falls inside one window would count as one. The breadth condition (2/3 of the 24 coins negative) was not measured. 2026 is a part year with 2 windows. All readings come from one setting of the windows and use no random-entry baseline. |
| H005 | - | market | open | none yet | Held strategies weakened in falling markets from 2022 on the old coins as well as the new ones, so the change is in the market itself, and a new strategy must fit how falls behave now: rebounds inside falling-labelled states, rather than lasting declines. | - |
| H006 | - | market | open | none yet | The very large gap on coin-days with no regime label may come from young or newly listed coins, which would make a strategy for recently listed coins a way to strengthen the portfolio; or it may be only the 2017 episode, which would make it no direction at all. | - |
| H007 | - | ideas | open | H007: comparison, open, keep | From 2022, in falling windows, the portfolio's trade entries do no better than random entries overall, but the reversal and seasonality ideas keep an edge while the large trend ideas lose theirs, so briefs for reversal-type ideas in falling markets are where new strategies would add. | E1 not met. The rule needs reversal-down above 0 with t above 2: it is -0.0353, t -0.153, so it fails. Seasonality-down is +0.5105, above 0, so that condition holds. Trend-down is -0.1046, at or below 0, so that condition holds. One condition fails. E2 not met. (a) needs every down difference within ±0.2 and every /t/ under 2: seasonality is 0.5105 with t 2.17, so it fails. (b) needs trend above both other groups: trend -0.1046 is below reversal -0.0353, so it fails. E3 met. It is the residual. What the result shows, in falling windows from 2022, with the difference measured against a random entry: - Seasonality is ahead: +0.51, t 2.17, 9 members, 4,282 trades, 379 clusters. - Trend is slightly behind: -0.10, t -0.83, 14 members, 13,461 trades, 963 clusters. - Reversal is flat: -0.04, t -0.15, 6 members, 5,672 trades, 737 clusters. - Trend's edge is specific to rising windows: +0.81 there (t 3.24) against -0.10 in falls. - Seasonality's edge is not specific to falls: +0.66 (t 2.65) in rising windows. What it does not show: - The groups share members. The 011 sides sit in both reversal and seasonality, 018-05 in reversal and trend, and 026-03, 026-04 and 031-01.g1 in seasonality and trend. The cells are not independent. - The seasonality-down mean leans on 026-04 short (+3.01, 64 episodes). - The t is computed by trade cluster, not by falling window, so the number of separate falls behind each cell is not tested (P6). - There is one setting and one seed. - 298 trades have no price bar. |
| H008 | - | ideas | open | none yet | 4 of the portfolio's 5 deepest falls went from peak to trough in 7 days or fewer, too fast for daily-horizon trend ideas to react, so briefs for 1h/4h-horizon ideas (using bars already on disk) that act within a crash could offset those losses. | - |
| H009 | - | ideas | open | none yet | The portfolio is concentrated in trend ideas whose per-day contribution fell sharply from 2022, and only one held strategy has an unnamed source, so briefs for a different source of return (e.g. volatility or volume regimes) could add return that is not correlated with the trend book. | - |
| H010 | - | portfolio | open | none yet | In its deepest and still-unrecovered fall, no held strategy gained and two long-trend strategies carried losses well above their share of positions, so the portfolio lacks a counterweight that earns when its long-trend book loses, which a new strategy could provide. | - |
| H011 | - | portfolio | open | none yet | Fall 1's losses gathered in a few alt coins (FIL, DOT, SHIB) at two to three times their position share while BTC lost little, so the portfolio lacks a strategy that is short or flat on weak alts when they lag; a relative-weakness strategy could offset such falls. | - |
| H012 | - | information | open | none yet | A strategy reading funding rates could find rebounds or continuations in falling-agitated markets that price alone misses, since no held strategy reads derivatives data and the portfolio lags holding in exactly those states from 2022. | - |
| H013 | - | information | open | none yet | A strategy that could read the market's state (BTC or the coin basket) beside a coin's own bars would add information no held strategy has. Market-wide falls and coin-level losses do not line up, so a coin's own regime misses a part of what moves it. | - |
| H014 | H001 | regime | open | none yet | From 2022, holding's sign on coin-days follows the year almost regardless of the coin's own label (negative in all 7 labels in 2022, in 6 of 7 in 2025 and 2026; positive in 5 of 7 in 2023 and 2024), so a long strategy in rising calm coin-days could strengthen the portfolio only where a market-wide label at the previous close separates the coin-days where holding gains from those where it loses. | - |
| H015 | H004 | market | open | none yet | From 2022 the basket's return over holding comes from a few broad rallies (4 of 14 windows, +26% to +108%), in which the portfolio trailed holding by 17 to 71 points, so new strategies that take part in market-wide rallies could add more than a short side for falls, which the portfolio already sits out near zero. | - |
| H016 | H007 | ideas | open | none yet | Seasonality-sourced ideas (calendar or time-based entries) are the only source of return whose entries beat a random entry in both falling and rising windows from 2022, while trend entries lose their edge in falls, so briefs for more seasonality ideas would add entry skill that does not depend on the market's direction. | - |

## The aspects of the layer's frame (`common/hypothesis.md`, "What the reasoning layer writes")

An aspect with no verdict is **not tested**: it is a next thing to test, never a conclusion.

| Aspect | Verdicts | State |
|---|---|---|
| market | 1 | tested (1 rejected) |
| regime | 1 | tested (1 rejected) |
| information | 0 | not tested: H012 open, H013 open; next: its turn |
| ideas | 1 | tested (1 open) |
| portfolio | 0 | not tested: H010 open, H011 open; next: its turn |

Tested: 3 of 5 (market, regime, ideas). Not tested: 2 (information, portfolio).

## The hypotheses out of the frame (R4: a rule of the workflow or a change of the portfolio; never tested by the layer)

None.

## The information requests (`common/information.md`)

None.

## The cost

| Step | Calls | USD | Seconds |
|---|---|---|---|
| diagnosis | 1 | 0.59 | 233.4 |
| plan_test | 3 | 0.35 | 81.8 |
| comparison | 3 | 0.00 | 34.6 |
| read_test | 3 | 0.58 | 77.0 |
| challenge | 3 | 0.58 | 86.0 |
| all | 13 | 2.10 | 512.8 |

## The research directions, ranked (`common/direction.md`; the rule: `common/reasoning_cycle.md`)

Ranked by the gap size in points of return its evidence measured, largest first; a direction with no measured size after them. Each is one `run_brief` call (its file in `directions/`).

None yet: no hypothesis supported in this campaign.
