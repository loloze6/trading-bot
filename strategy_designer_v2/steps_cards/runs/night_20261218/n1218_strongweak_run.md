# n1218_strongweak_run: strong and weak coins (night of 2026-12-18)

Theme: `themes/strongweak.theme.txt`. Command: `run_brief --run n1218_strongweak_run --data-use 2 --budget 20` (no target box, no need). Branch `n1218_strongweak_run`. Times UTC.
Stop: budget reached, 20.54 of 20.00 USD. Run in three calls (02:51 start; stopped 04:00 by the usage limit at the components step; resumed 05:49; stopped 06:05 for the test fix; restarted, ended on the budget about 06:45).

## Counts
| What | Count |
|---|---|
| Briefs written from the theme | 1 (133). Two more from step 7's discoveries: 134 and 135 (5 ideas, none tested) |
| Ideas written by step 2 for brief 133 | 8 (more from step 7 lines: 19 ideas run in all) |
| Ideas through step 3 | 19: plan 17, "missing components" 2 (133-03 top-gainer rank rises; 133-04 bottom-loser rank falls) |
| Plans that read the other coins | 17 of 17 (CoinAgainstMarketComponent in 18 plan texts, MarketMoveComponent 6, CoinRankAmongCoinsComponent 2, CoinBehindLeadersComponent 1) |
| Backtested (step 4 ran) | 17; 1 of them (133-06.b2.b2) failed at step 4 (below), so 16 with a record |
| Step 5 | confirmed 1 (133-06.b2.b1.b3, +2.84); inconclusive 8; no effect 7; no verdict 1 |
| Step 6 (on the 16) | not profitable enough 16; profitable 0 |
| Real and paying | none |

## The brief (quoted)
> Question: when a coin has moved ahead of, or behind, the other coins of its market over the recent past, does that lead carry on in the coin's own next moves, or is it given back?
>
> The lead is read from the coin's bars and the others' bars at the same time: its place in the ranking of recent moves, and its move against their average.
>
> Reasons it could carry on:
> - Coin-specific news and new demand spread slowly. Holders of one coin, and allocators who look at the market only from time to time, learn of it late and buy in turn.
> - Traders watch the lists of top gainers and losers and rotate money into the leaders. That attention-driven buying arrives after the lead is visible.
> - Money rotating out of laggards to fund the leaders keeps the gap growing for a while.
>
> Reasons it could fall back:
> - A coin that outran the others may have done so on urgent, information-free flow concentrated in one book, such as a squeeze, a listing rush or a single large order. Liquidity providers who absorbed it are repaid as the price returns toward the group.
> - Holders who balance their coins back to fixed weights sell the leaders and buy the laggards.
> - A coin far behind the group invites bargain buyers who judge it against its peers.
>
> Which force wins may depend on how recent and how large the lead is. I do not know a reason for one side to win in every kind of market, so this stays a question.
>
> It is shown to carry no information if a coin's place among the others, or its move against their average, says nothing about the direction or size of its own next moves, once the whole market's move over the same bars is set aside.

## Confirmed by step 5, not paying
133-06.b2.b1.b3_crash-day-laggard-next-day-bounce_1d: a coin that fell most on a market-crash day bounces the next day. Step 5 confirmed (+2.84); step 6 failed Sharpe minus holding's Sharpe and Calmar. No box and no common record folder. Its three follow-ups (d1, d2, d3) were no effect / inconclusive / inconclusive, none paying (d3 failed only Calmar).

## Components built
None. The components step ran once (04:00): the model call was refused by the usage limit. After the restart the loop did not call it again. So the orchestrator's check ("first build after the restart passes its checks") could not be made.

## USD by step (run_brief + run_idea journals)
step 1 brief 2.26, step 2 ideas 0.34, step 3 plan 2.19, step 5 verdict 3.18, step 7: 7.g 5.03, 7.b 3.60, 7.c 3.32, 7.d 0.62; steps 4 and 6 and the charts 0.00. Journals total 20.5; the spend line says 20.54.

## Failures and what the new layer got wrong
1. **133-06.b2.b2 (step 4):** every window failed `warmup_prefetch: strategy not ready after 475 warm-up bars -- required_bars=475, stable_bars=475 loaded (a hole in the loaded history?)` (`04_backtest/n1218_strongweak_run/backtests/133-06.b2.b2_agitated-underrun-next-day-bounce_1d/run.md`). Steps 5 and 6 then had no record. The idea's backtest was also the one running when I stopped the loop; the failure text is the engine's own, not from the stop. Cause not investigated: a config that needs 475 bars (agitation window with the market component?) is not covered by the prefetch.
2. **133-03 and 133-04:** the rank ideas were answered "missing components" at step 3 (cost 0.08 and 0.07). The `components` step could not answer (usage limit at 04:00); not retried afterward.
3. **Usage limit** stopped the run at 04:00 to 05:49 (components step).
4. **Test broken by D7:** the orchestrator's instruction; I cherry-picked `f97d28d80c5` as `78ff9a36014` (two test files, no code); the two test files pass (30 passed). No wish of this run had been answered "cannot build" (no not_built folder, no index or journal line), so nothing was re-opened.
5. The step 7.g line answered "bars table held 0 coins and 0 rows" for 133-06.b2.b2 (from failure 1).
6. 12 ideas were chased on the 133-06 line (one-day laggard bounces after market falls): 10 of the 19 ideas stayed on one theme root, all still about the coin's own next move against the others.

## My reading in five lines
1. The new layer works end to end: briefs, ideas and plans read the other coins (17 of 17), and the outcome stayed the coin's own next move; steps 3 to 7 ran on it.
2. Nothing pays: 16 of 16 failed step 6, mostly Calmar and the Sharpe-above-holding measure.
3. The only signal is one-day: a coin that fell most on a market-crash day bounces the next day (confirmed once, +2.84); it does not survive in a book (Sharpe not above holding). The 14-day and monthly carry or fade ideas show no effect.
4. The rank-based ideas (133-03, 133-04) were never tested; the one engine failure (475-bar warm-up) hides one idea.
5. Not a verdict on the theme: the run drew 12 coins and used 20 USD; the crash-day laggard line is the one to take further (more coins, step 7's 7.b proposals) if the operator wants.
