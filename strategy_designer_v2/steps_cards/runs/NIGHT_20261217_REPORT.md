# Night of 16-17 December 2026: report, session by session

Written 2026-12-17 about 14:30 Paris, from each branch's files (records, run tables) and the sessions' messages.
Times are Paris time. Nothing was merged into the working branch or master; every change is on its own branch.

## The operator's request for the night (verbatim)
- "No, i want to spend budget ! Be creative, think deeply"
- "Here we have a lot of area we can work on and where you can spend night iterating : stepping back - think logical
  - design - test."
- "Improvments freely tested and noted with tomorrow review for me to approve the improvments identified. Free on
  launching sessions and proposing innovative ideas. You having our main primary obejctive of making a live trading
  (portfolio + coin) stronger"
- "for the one at 0 budget i would expect the session that run it to look at results, think deeply and iteterating on
  results seen : stepping back around the need - think logical - design - test. So the need should be clear, kept in
  mind by these sessions all the night !"
- "if you spend 400 or 500 usd it is fine - budget is free. I just really want the sessions to be productive"
- "session in opus 5.5 high effort"

**The need given to every session** (written at the top of each record, re-read at each iteration): "Make the live
trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on years not used to
choose."

## Timeline of the night
| Paris time | What happened |
|---|---|
| 01:04-01:06 | 10 sessions launched (Opus 5.5, high effort), each on its own branch |
| 01:10-04:00 | the sessions work; I answer their questions (decisions below) |
| 03:54-04:15 | second wave: 3 research runs on the new capabilities (market, funding, average trade size) |
| about 05:00 | **first stop**: the account's usage limit stops 11 sessions and this one |
| 08:15 | restart after your "Continue - budget is back" |
| about 10:30-12:00 | **second stop**: every session shows "failed" again; the last commits are at 10:16-10:28 |
| now | nothing running; the research runs have not spent their budgets |

## Money
| | USD |
|---|---|
| 9 research runs, measured from their tables | 150.65 |
| session 3's two trials | 5.21 |
| **spent** | **about 156** |
| committed (budgets given) | 320 |

---

## Session 1: portfolio creation (no run budget; measures only)
**Branch** `night20261217-portfolio-creation`. **Record** `runs/NIGHT_20261217_PORTFOLIO_CREATION_RUN.md`.

**Main objective (the operator, verbatim):** "First the portfolio creation where we did not find the good "logic" that
would have a strong rationale. Standard. Clean. And justified. That can be a session run in autonomy all nights until
we reach our objective."
**Its own need as given:** a rule of portfolio creation (which strategies enter, at what weight) with a clear business
reason, standard, clean, that beats today's rules on years not used to choose.

**Instructions given:** iterate all night (step back, a hypothesis with its reason and expected outcomes written
before, the simplest test, the reading); inputs read on windows 1-18 where possible, judged on 19-32; change nothing in
`combine`; leads offered: the v14 to v18 drop, why "pays alone" and "one per related set" carry value, standard
allocation, the boxes' role.

**Round 1 (01:10-01:15): the v14 to v18 drop**
- Action: rebuilt v14 and v18 on today's records.
- Observation: v14 reads +59.6 % at a 20 % fall on today's records, not the stored +80.4 %; the stored figure came
  from records made before the stable-bars rerun. The rules' own part is 6 points, all from one strategy (028-04)
  that entered when rule 2 moved from "earns" to "not shown to lose".

**Round 2 (01:15-02:12): the judge itself, the timeline, the weights**
- Observation: judging each half at its own risk scale can reverse the reading (risk weights beat today's on each
  half, yet lose over 2018-2026 at one scale in 18 to 20 of 21 paths).
- Decision (its own): judge walk-forward at one scale.
- Observation on that judge: today's rules hold (rule 5 beats equal and risk weights; one strategy per related set
  beats none). "First found wins" sits at the 35th percentile of random orders: the timeline costs nothing measurable.
- My action: passed the method to session 2.

**Round 3 (02:20-02:47): a first candidate, C1**
- C1 = no "pays alone" + among related strategies, the one related to the fewest others first + rule 5.
- Observation: +62.0 % against +50.2 %, 18 of 24 windows (luck 1.1 %); chosen on 1-18, judged on 19-32: +29.1 %
  against +21.0 %, 10 of 14 (luck 9 %).
- My decision: asked for the count of variants tried, an independent check, the business reason, what it changes live.

**Round 4 (03:00-04:16): C2, then the lookahead**
- C2 = rule 4 keeps the largest set of strategies no two of which are the same bet (order-free).
- **Observation, the night's main finding:** "pays alone" (step 6) is read on 2018-2025 records, so every test of
  portfolio rules since 4 December admitted strategies on the very years it judged. Recomputed using only the past at
  each date, today's rules fall from +61.0 % to +41.4 %; C2 from +65.7 % to +48.4 %. C2 still ahead: 15 of 24 windows
  (luck 15 %), Sharpe 1.85 against 1.56.
- My decision: make it solid first (the other verdicts, the final test's level, one table for you).

**Stop (about 05:00 to 08:15).**

**Round 5 (08:18-08:57): the honest figures and the final recommendation**
| Yearly return at a 20 % worst fall | As stored | Measured honestly |
|---|---|---|
| v8 (live) | +68.2 % | **+33.6 %** (Sharpe 1.50) |
| today's rules (v24) | +58.5 % | **+41.4 %** (Sharpe 1.56) |
- Observation: v8's final test on 7 unseen coins gave Sharpe 1.48, which matches the honest level (1.50), not the
  stored one (2.08). The other inputs read on all years (placement, box test, correlation) add only -2 to +6 points.
- **In plain words: expect live about +35 to +40 % a year at a 20 % fall, not +55 to +68 %.** On 2026, the only
  months no verdict saw, v8 and today's rules are about flat (-5.8 % and -2.4 %, 8 months).
- **Recommended rule, "C2 + ERC":** admit on step 6 without its Calmar check; among related strategies keep the largest
  set of distinct bets (no order); give each the same share of risk. Honest walk-forward 2018-2026: +68.3 % against
  +41.4 %, 20 of 24 windows (luck 0.1 %), 11 of 14 on 2022-2026.
- Its reason, in its two sentences: "the portfolio earns more at the accepted fall when it holds as many really
  distinct bets as possible, each carrying the same share of the risk. Today's rules refuse real bets whose own fall is
  too deep for a strategy run alone, and keep whichever version of a bet was found first."
- Its own risks: found among about 90 variants (luck figures understate chance); worse on 2026 (-4.6 % against
  +1.5 %); a big change (built today 34 strategies, keeps 7 of v8's); about a fifth of the money in two short
  strategies. The only independent check left: a final test on new final coins.

**Other information**
- Its list for your approval (9 items): state the lookahead on every portfolio figure; the walk-forward judge; rule 4
  as the largest set; rule 2 without Calmar; ERC weights; common records for the strategies that fail Calmar only;
  the final test on new coins; common records for about 180 more strategies; what not to adopt.
- It names tonight's direction run's finds as exactly the kind C2 admits and today's rules refuse (not in its data).

---

## Session 2: coin selection (no run budget; measures and engine time)
**Branch** `night20261217-coin-selection`. **Record** `runs/NIGHT_20261217_COIN_SELECTION_RUN.md`.

**Main objective (the operator, verbatim):** "Same than one - our coin selection mechanism has been designed quickly.
Same approach - budget to spend."
**Its own need as given:** a rule that says which coins the live bot trades, justified, standard, that beats the present
choice (the 24 tested coins) on years not used to choose, after live costs. Your earlier words on the ranking (topic
71): "either we remove it, we enhance it, or we use it".

**Instructions given:** iterate all night; strict data-use rules (never a final coin); a luck figure each time; leads:
does a coin's result persist, do slow traits predict, why the ranking failed, how many coins.

**Round 1 (01:10-01:30): why the ranking failed**
- Observation: the ranking's diversification term rewards coins with a low correlation to the market ("moving on their
  own"), which is the trait that predicts lower v8 earnings on a coin; the ranking's order and that correlation agree
  at +0.68 (PAXG 3rd, BTC, ETH, LTC 22nd to 29th). Its cost term varies 4 times less than v8's Sharpe across coins.

**Round 2 (01:30-01:45): the ranking measured fairly**
- Observation: using only what was known at each date, its lists earn less than random lists of the same size in all
  4 variants (e.g. +10.2 % a year at a 20 % fall against +28.1 % for the present choice).
- It asked to fetch about 15 more Kraken coins and run v8's books on them (engine only).
- **My decision: yes**, with conditions: no coin of the present final draw; the price files not committed; its record
  says these coins have now been read with v8's books; expected outcomes written first.

**Round 3 (02:15-02:20): "the most traded coins", then its own correction**
- First observation: the 5 most traded coins beat the present choice (+61.7 % against +28.1 %).
- Its own correction minutes later: the gain is BTC and ETH alone; without them, leaning on traded value does nothing.
- A softer version that keeps every coin and leans toward the largest markets: +41.2 % against +28.1 % on 2022-2026,
  luck 0.6 %. Evidence: two coins.
- My decision: asked it to recheck its results with session 1's walk-forward method.

**Stop (about 05:10 to 08:15).**

**Round 4 (08:20-10:16): the independent checks, the final recommendation**
- The coins no step had used: 7 illiquid coins and 18 venue coins, v8's books run on them. Observation: outside the
  research universe (thinner, younger, less market-led) v8 earns less (32 coins, luck under 0.01 %); the "pure luck"
  explanation of topic 71 is ruled out.
- Final recommendation:
  1. The live list: every coin of the research universe that qualifies, minus your risk exclusions, reviewed at each
     final draw. It does not beat the present choice; it makes it a standard rule.
  2. Remove the ranking as a way to choose coins; keep its measured costs and hard filters as readings.
  3. As many qualifying coins as possible (the return still rises at 19 coins).
  4. As a sizing candidate, not a coin rule: lean money toward the largest markets; evidence is BTC and ETH, v8's best
     coins every year since 2019. To confirm on the live file through the judge.

**Other information:** 25 more coins have now been read with v8's books (named in its record) and are no longer unseen
for them; the 5 final coins of the live list were never read; ZEC and XMR, excluded by you for risk, were among v8's
best coins (information only).

---

## Session 3: a strategy reads other coins and the market (a layer of the bot)
**Branch** `night20261217-market-layer`. **Record** `runs/NIGHT_20261217_MARKET_LAYER_RUN.md` (review document at its
top).

**Main objective (the operator, verbatim):** "Flrst line - comparing coins, we cannot with research workflow. But i
think that is your point 3, right ? If built, it should be a layer correctly designed in the backtest bot itself (!
This part is used everywhere, even in live so ask agent to be careful on implem and keeping standardization, clean and
structure with have in current code)"; and "session 3 and 4 should not stop. I do not see why you would need me -
sessions can think deeply by themselvle, ask you and you know me and my guidelines so..."

**Instructions given:** picture first, then 2-3 designs and one recommended, then build, prove (same files today, tests
before and after, no lookahead, live unchanged), first components, one trial idea, report; never stop for approval:
ask me.

**Round 1 (01:05-01:19): the picture and the design**
- Decision (its own): the market enters through the bot's existing mechanism for extra data (feeds), not a new one.
  "The market" = the equal-weight average move of the 25 portfolio coins, never a final coin.
- It asked: three research rules refuse any idea comparing coins; change them? **My decision: yes, on its branch, as
  one general rule**, the 1,474 past ideas classed exactly as before, every changed line listed for you.

**Round 2 (01:20-02:20): build and proofs**
- Proofs: 8 reruns of 4 v8 strategies (one hourly) byte-identical; bot tests 1,841 to 1,858; cutting other coins after
  a date changes nothing before it.
- It asked: build the live side tonight? **My decision: yes**, on its branch only, a portfolio that reads no market
  column must run exactly as today, a test for a missing coin's candle, listed apart for you.
- Stage 5-6: 3 components (the market's move, the coin against the market, the coin's rank); one trial idea through
  steps 3 to 7 (2.42 USD), nothing broke.

**Round 3 (02:37-03:53): the research rules, a delay**
- My instruction (02:37): make the steps' picture of the data derived from one card (what a strategy can read), so any
  new data reaches the steps with no further edit.
- Observation: my messages reached it only at 03:48: it was in one long turn of waits. I sent the go as an interrupt.
- Pushed at 03:53 (commit `762984d5b46`): one row per kind of information in `data_available.md`, rendered into steps
  1 and 2; "provided" now means handed to a strategy; with today's data the prompts say what they said.
- Also done: the live side built and proven (6 tests); an independent review with two fixes; topic 76 (an idea about a
  coin against the market is scored on the coin's own return, market move included).

**Round 4 (04:16): a fix from its hourly trial**
- Observation: step 3 set a threshold (±0.3) that the measure almost never reaches (98 % within ±0.14).
- Fix: the catalogue gives each market component's measured spread (commit `7f29c2dff9e`), passed to the market run.

**Round 5 (08:20-08:35): the review document**
| Item for your approval | Its verdict |
|---|---|
| A. backtest side of the layer (shared code) | ready to merge |
| B. live side | code can be merged (inert otherwise); no market-reading portfolio live before a watched paper run and a measure of Kraken's request limit |
| C. research rules derived from the data card | ready to merge |
| D. the three components | ready to merge |
| E. speed changes | ready to merge |
- Final suites: bot 1,841 to 1,867 passed; cards 645 to 651 passed, the same 6 failures as before; live 103 to 103
  plus 8 new; v8 reruns 40 of 40 files identical.

**Other information (found elsewhere, not patched):** a column of the backtest's files holds the final balance on every
row; 6 cards tests fail before and after its change (v8's reference numbers among them); line 7.b proposed final coins
in a run without `--data-use 2`; Kraken's request limit not measured.

---

## Session 4: the data map
**Branch** `night20261217-data-map`. **Record** `runs/NIGHT_20261217_DATA_MAP_RUN.md`; the map `common/data_map.md`.

**Main objective (the operator, verbatim):** "Point 4, i would even enlarge it to various type of data. Card created of
course with all finding and cartography around data we could seek - with historical and live check, update frequency,
coin (if relevant). We coule even launch research workflow with that (same than 3)"; and the same "should not stop".

**Instructions given:** the map with real checks (history, live, frequency, coins, point in time, what the repository
holds); a ranking; what v8 already pays in funding; the first ready series made usable through session 3's mechanism;
report when a research run can start.

**Round 1 (01:07-01:42): the map**
- 33 series, 527 checks on the 24 live coins.
- **Observation: the backtest counts no funding**: v8 would pay about 2.25 points a year (7.3 in 2020).
- Observation: Kraken keeps only 12 months of funding history; what is not saved is lost.
- It proposed: Kraken's own funding rates, Binance's before. **My decision: yes**, after a coin-by-coin check of how
  alike the two are, with the source marked.
- My lead sent (01:13): the bar files hold the number of trades, which a step had just refused (session 5).

**Round 2 (01:42-03:02): first series usable, the checks**
- Funding readable end to end; buy against sell volume too.
- Check made: Binance stands in well for Kraken on 15 coins, poorly on 10 (AAVE, ALGO, CRV, FIL, GRT, INJ, LDO, LTC,
  NEAR, ONDO).
- The number of trades was not readable by any strategy (and not live); built as a feed with an average trade size.
- **My decision:** stop adding series; first each needs its no-leak note, proof and live need; rank the best two.
- It fixed a leak of its own: S&P 500 and VIX first read a Friday close on Sunday, before publication.

**Round 3 (03:29-04:57): ranking, the venue's flow, funding as a cost**
- Its two best series: funding, then average trade size.
- Observation: buy/sell flow belongs to the market it was measured on (Binance against Kraken correlation 0.10; Kraken's
  older contracts against its current ones about 0.1): not joined.
- It proposed funding as a cost in the backtest, off by default. **My decision: yes**, separate commits, proofs both
  ways. Built: switch on, the charge is within 4 % of a hand sum.
- It merged session 3's rule and showed me the rendered steps; I launched the funding and trade-size runs.

**Round 4 (04:51 then 08:40): a defect found by the funding run, fixed**
- On daily bars the funding data carried only the day's last hourly rate. Fixed (commit `93fdec8ce4a`): a bar carries
  the funding paid over it; hourly bars unchanged.

**Final state (08:45-08:58)**
- Readable in the backtest (none live yet): funding; trade count and average trade size; Kraken's liquidations, open
  interest and taker flow; Fear and Greed; S&P 500 and VIX; bitcoin's implied volatility (DVOL).
- Bot tests 1,866 to 1,901 passed, 0 failed; cards: the same failures as the base.
- Its 7 items for your approval: A the map; B each series; C funding as a cost (off); D the trade-count feed; E keep
  Kraken's funding history (a recorder proposal, not built); F "provided" counts what a strategy is handed; G DVOL.
- Blocked: the live bot reads no feed yet; hosts refused (Binance API, Bybit, BitMEX, Reddit, Yahoo); paid keys
  (Glassnode, Coinglass, CryptoCompare, Santiment); your bulk Kraken funding export (2022 on, on your Windows machine)
  would replace the poor stand-in.

---

## Sessions 5 to 9: five research runs without a direction (35 USD each)
**Main objective (the operator, verbatim):** "Second, we can launch various and innovative research workflow - we
have several categories of ideas that are left aside (see we have a way to categorize ideas "type" that is left
aside). We could launch 7 sessions of 30/40 usd with different brief without direction, to enlarge our pool of idea."
On one theme: "5 to 9 "ideas held a month or more", i do not like - too low frequency reduce the number of case and
number of trades." (replaced by fast ideas on 4-hour bars)

**Instructions given to each:** one run, its theme exactly (`runs/night_20261217/themes/`), `--data-use 2`, keep it
alive until the budget is spent, report at once if blocked or off its theme, change no code; results file and one
message at the end.

| Run | Theme (kind left aside) | Ideas | USD | Confirmed real | Real and paying |
|---|---|---|---|---|---|
| 5 volume | volume as the main information | 8 | 7.88 | 2 | 0 |
| 6 statistical model | a model fitted on past data | 19 | 22.26 | 5 | **2** |
| 7 hour of day | seasonality within the day, hourly bars | 10 | 11.32 | 4 | 0 |
| 8 divergence and levels | divergence, support and resistance | 25 | 26.12 | 1 | 0 |
| 9 fast 4-hour | fast ideas on 4-hour bars | 15 | 18.37 | 3 | **1** |

**Per run, what happened**
- **5 volume.** Round 1 (01:08-01:12): my theme named the number of trades; step 1 wrote a brief on it, step 2 refused
  it twice ("the bars hold only open, high, low, close and volume"), 0.72 USD. **My decision:** the theme corrected to
  volume only; the finding passed to session 4. Round 2 (from 01:20): briefs 134 and 135; 2 ideas confirmed (heavy-volume
  falls rebound, also in declines), both fail on "Sharpe minus holding's". Then the stops.
- **6 statistical model.** Briefs 133 to 136, 138. Real and paying: **135-01** (after a sharp move in a rising market,
  the next day rises) and **136-01.g1.e2** (a fall scaled to the coin's volatility rebounds). Confirmed but not paying:
  134-01 (fails Calmar only), 136-01, 133-03.g1.b1.
- **7 hour of day.** Brief 133 (quiet hours). 4 confirmed, among them 133-03.b1 "thin-hour falls rebound" at t +10.68,
  the strongest evidence of the night; none pays after costs (ideas that trade every hour).
- **8 divergence and levels.** Brief 133 (tested lows and highs), 25 ideas, 10 inconclusive; 1 confirmed (a broken low
  keeps falling, more coins), not paying.
- **9 fast 4-hour.** Brief 133 (sweeps and reclaims), then 136, 137. Real and paying: **133-01.c1.g2.b1.b2** (a deep
  breakout on heavy volume continues). Confirmed: its variant in the day session (fails Calmar only); 136-01 "breakout
  volume graded follow-through" at t +6.99 (fails "minus holding's").

**Other information:** every run stopped twice on the usage limit and was resumed at 08:16; each recorded which idea
or step was cut. None reached its budget.

---

## Session 10: the reasoning layer's direction, judged inside the run (40 USD)
**Branch** `v8coins_direction_run`.

**Main objective (the operator, verbatim, the night before):** "make the reasoning workflow succesfully finding a
direction that have led to a major portfolio improvment after his run in the research workflow". On the budget: "One
research run at 150usd is a lot of looop and might risk the overfitting" (so 40 USD).

**Instructions given:** the run on v8's direction with `--need v8coins` (the judge inside every idea); check after two
ideas that the judge files exist; report at once if the judge fails.

**What happened**
- Round 1 (01:04-05:14): briefs 133 (feeble rebound after a sharp drop), 134 (calm failed rebound slide), 135 (two-day
  rise reversal). The judge worked on every idea, as built on 16 December. At 04:30: 10 of 12 reduce v8's loss in its
  worst falls; 2 real and reducing it in both windows.
- Stop, resume at 08:16 (I asked it to list the register key of every idea real and reducing the cause).
- At its last commit (10:18): 25 ideas, 28.00 USD.

| Judge's answer | Ideas |
|---|---|
| reduces the cause | 19 of 22 judged |
| confirmed real | 5 |
| **real and reducing the cause in both windows** | **3**: 134-01.g1.b1.g1 "falling calm weak rebound slide" (+0.67 / +6.31 points), its .d1 "calm slide falls twenty days" (+1.55 / +1.88), 135-02.b1 "two-day rise reversal, more coins" (+15.50 / +3.49; its step 5 t is -2.50) |
| real and paying alone | 0 (the first two fail on Calmar only) |
- Reading: last night's run on the old direction had 0 ideas that reduce the cause; this one has 19. The direction
  does what it was designed for. **Not measured yet:** whether adding them makes v8 stronger at the accepted fall.

---

## Second wave: three runs on the new capabilities (35 USD each)
**Main objective (the operator, verbatim):** "We coule even launch research workflow with that (same than 3)".

| Run | From branch | Ideas | USD | Confirmed | Real and paying |
|---|---|---|---|---|---|
| market (the coin against the market) | market layer | 13 | 17.39 | 1 | 0 |
| funding | data map | 10 in the table, +1 reported | 12.62 | 1 reported | **1** (reported 10:15) |
| average trade size | data map | 10 | 6.69 | 3 | **2** |

**Market run.** Launched 03:54. Brief 133 "a coin's gap from the market's move over a bar is given back": all 4 ideas
really read the market. Merged session 3's spread fix between two ideas (04:31). 1 confirmed (a lagging coin rebounds
next day), not paying. First run ever on this kind.

**Funding run.** Launched 04:15. Brief 133 "crowded funding unwinds", 7 ideas, all reading funding.
- Round 1: 6 of 7 stopped at step 3; cause: daily bars held only the last hourly rate. Passed to session 4, fixed.
- Round 2 (08:50): it asked two things. **My decisions:** the 5 components refused because of that data limit are asked
  again once (no standard way exists: it removed their lines in one commit naming the reason); the funding ideas go
  first (by the one-idea command), because the ranking would have spent the next 6 turns on price ideas found by
  chance.
- Round 3 (10:15): **133-06.c3 "high funding rally persists"**: long when a coin rose over the last day and its
  funding is above its 90-day mean. Step 5 confirmed (t 2.57, 229 cases); step 6 pays (+12.9 % a year).
- Round 4 (10:17), the split I asked for:
| Part | Real? | Yearly | Cases |
|---|---|---|---|
| 6 coins Binance covers well | confirmed | +13.6 % | 123 |
| 6 coins Binance covers poorly | not decided | +6.8 % | 106 |
| Binance's years 2020-2025 | confirmed | +15.1 % | 185 |
| **Kraken's own months, 2026** | flat | **-3.7 %** | 44 (below the 100 the test needs) |
- Reading: a lead, not a live candidate: it rests on Binance's years; Kraken's own history is too short to decide.

**Average trade size run.** Launched 04:15. Real and paying: **133-02.g2.d1** "a burst of small trades on a rise keeps
rising" and **133-02.g2.d2** (the same in an uptrend); 133-02.g2 confirmed, not paying. 5 ideas wait on components.

---

## All research runs together
| | Ideas | USD | Confirmed real | Real and paying |
|---|---|---|---|---|
| 9 runs | 135 | 150.65 | 25 | **6** |
The 6: 135-01 and 136-01.g1.e2 (model), 133-01.c1.g2.b1.b2 (fast 4-hour), 133-06.c3 (funding, a lead), 133-02.g2.d1 and
.d2 (trade size). **None has been judged against v8 or entered a portfolio** (nothing is merged).

## What the night says, taken together
1. **The portfolio's honest level is lower than we thought** (v8 about +34 % a year at a 20 % fall, not +68 %). This
   matters most for what to expect live.
2. **Two results point the same way without having seen each other:** the reasoning layer finds strategies that are
   real and reduce v8's loss but do not pay alone; session 1's recommended rule is the one that would admit them. A
   lead, not a proof.
3. **The workflow can now test kinds of idea it could not test yesterday** (the market, funding, trade size); the first
   runs on them found 3 real and paying strategies (one of them resting on stand-in data).

## Gaps in the workflow found tonight (for your list)
1. No way back for a component refused because of a data limit, when the data changes.
2. No rule to retest an idea whose data was corrected.
3. No standard way to give a run a list of ideas to test first; discoveries off the theme outrank the theme's
   follow-ups (line A33), which spends a run built for new data on price ideas.
4. A session in one long turn does not receive messages: it must check every 15 minutes.
5. The usage limit stopped the night twice: the plan should say what to do when it hits.

## Open points
- 5 tests of v8's reference numbers fail (21.69 % worst fall from today's records against 21.38 % expected).
- The live bot's real funding and costs are not in the repository.
- Nothing is merged; every change waits for your approval on its branch.
