# The night of 17 to 18 December, in plain words

Written 2026-12-18 about 09:45 Paris, from each branch's record and the sessions' messages. Times are Paris time. The
journal with every message and decision: `NIGHT_20261218_RUN.md`.

## First, one question for you
**Does the bot trade real money today?** The repository says paper only: `live_preparation/06_live.md` (8 December)
says "no real order ever sent", and the host runs v8 on paper. Only one note (`topics/NEXT_STEPS.md`) says "first live
order 2026-12-09". Sessions E and F found the same mismatch.

## The night in brief
- I launched 6 work sessions and resumed 4 research runs at 00:30. I added 4 market runs (02:42 and 03:47) and 3 data
  runs (04:32).
- The account's usage limit stopped everything three times: briefly at 01:30, from 04:37 to 06:40, and again from
  about 08:15. Six runs are stopped mid-way.
- About 120 USD was spent on research runs, out of 220 given.
- Nothing has been merged. Everything waits on its own branch for you.

---

## Session A: the portfolio rule

**Your words:** ""keep the largest set of really different bets" ok if we define properly and cleany the terms "set"
and "bets" meaning busines definition and card." and "ok but we still need to compare the versions of portfolio on same
coin and window to take only the variable "rule of creation". Still ok to test it also on new draw as well."

**What it did:**
- It wrote the definitions card first (`common/distinct_bets.md`):
  - **a bet** is what a strategy stakes money on, read from what it earns, not from its idea's words;
  - **two strategies make the same bet** when their daily results move together closely (at least 0.6) on the days
    where both trade;
  - **the largest set** is the biggest group of strategies in which no two make the same bet.
- It made the honest judge a standard tool: each year is judged only with what was known before it.
- It wrote today's rules and the new rule as two versions of the portfolio's rules. Today's rebuild v24 exactly.
- It compared the two on the same 197 strategies, the same 25 coins and the same periods. Only the rule changes.
- It ran the final test on 4 coins never used (ICP, CVX, QNT, MANA).

**What it found:**

1. **The new rule is clearly better on the same coins and years.**
   - At the 20 % worst fall you accept: **+59.6 % a year against +41.4 %** for today's rules.
   - Better in 17 of 24 periods; by luck, about 3 chances in 100.
   - 2018-21: +106 % against +76 %. 2022-25: +41 % against +24 %.

2. **It does not put more money in the market; it earns more per dollar.** Its weights looked like 7.8 times more
   leverage. They are not: the money actually in the market is the same, 43 % of capital on an average day against
   41 %.
   - At the same money: +57.1 % against +41.4 %.
   - Return per dollar: 1.39 against 1.00.

3. **On the 4 new coins, it is slightly better, but the test cannot tell the two apart.**
   - +12.4 % a year against +8.3 %; Sharpe 0.70 against 0.64.
   - It wins 10 of 17 periods, which happens by luck one time in three.
   - Both rules earn little there mostly because of the coins themselves: simply holding them did as well.

4. **2026 goes against it:** −6.3 % against +2.0 % (8 months).
   - The cause is the third part of the rule (each strategy gets the same share of risk). It puts more money on a few
     strategies that happened to lose in 2026: the worst 3 make half of the loss.
   - In 2022-25, the same mechanism made the gain.

5. **The three parts only work together.** Each part alone gives +42 %, +24 % or +42 %; the three together +59.6 %.

6. **With tonight's new strategies,** today's rules take none of the 17 (none pays alone). The new rule takes 3,
   including one from the direction run that reduces v8's losses. Result: +70.5 %.
   - Not a clean figure: the direction run chose its strategies by reading every year, 2026 included.

7. **Two figures for every portfolio version** (the stored one, the honest one):

   | Version | Honest figure |
   |---|---|
   | v8, live | **+26.3 %** (stored +68.2 %) |
   | v9 to v17 | about +26 to +27 % |
   | v18 to v24 | +34 to +41 % |

   - Yesterday I told you +34 % for v8. That was v8's strategies under today's rules. Under v8's own rules the honest
     figure is +26.3 %.

**Its own warnings:**
- About 90 rule variants were tried on these years the night before, so part of the gain may still be luck.
- The 4-coin final draw is weak evidence.
- 2026 is against the new rule.

**What it recommends:**
- adopt the new rule (the main test says yes, the draw cannot tell, 2026 says caution);
- show the honest figure beside every version, and run the judge after each new version;
- the final test can test several versions at once, and resume after a machine stop.

**My decisions:** I asked three extra questions (why 2026, why the new coins earn so little, whether it uses more
money). A practitioner would ask them before approving.

---

## Session B: the market layer, rebuilt on raw data

**Your words:** "I would have prefer the component to have raw data of the market (coin in used in the backtest/live
traded list of coin) - at least the close / volume for each coin, even better of all ohlcv. And then make the
aggregation into the component itself." and "we do not need watched paper run - look at live trading steps we did for
current bot version (baxktest on server, mock, etc..) we just need to do the same".

**What it did:**
- A strategy now receives the whole candles of the other coins of its own list, raw; the component does the
  aggregation. The old pre-aggregated market feeds are removed.
- Live, the other coins come from the candles the bot already fetches for its own coins: no extra request.
- It rebuilt the 3 market components on the raw candles and added 2 (coins moving together; a coin behind the
  leaders).
- It ran your live steps: backtest mode and the mock on Kraken's own candles.

**What it found:**

1. **Nothing changes for today's strategies:** v8's 48 files are identical. The old market values are recomputed
   exactly from the raw candles (108,925 of 108,925 hourly values).

2. **Mock on 30 days of Kraken's own candles:** every decision is replayed identically (204 of 204), and Kraken is
   asked only for the 12 coins traded.

3. **Backtest mode:** 191 of 204 identical. The 13 others are all on ZEC (the engine counts one more last bar). It is
   an older issue: plain v8 does the same on the old code.

4. **One check fails: P3**, the account's money compared with the sum of the strategies' records, before costs.
   - With an hourly strategy reading the other coins, the gap is 0.82 % over 30 days; the limit is 0.5 %.
   - The same strategy on its own coin's price passes. Cause not found.
   - **So: ready for research, not for live.**

5. **A big speed gain:** the engine asked git for the code version once per period, and git is slow on this
   repository. Now once per run: a daily period takes 1.2 s instead of 6.5 s, with identical files.

6. **Its own mistake:** it said "proven" without rerunning all the bot's tests after its last fixes. One older test
   was broken, and every new component in the market runs failed on it until 08:00.

**What it recommends:** approve item by item, from session C's merged branch (it holds both B's and C's work). Live
use only after P3 is explained.

**My decisions:** the market runs took B's test fix. The components wrongly refused because of it were re-opened.

---

## Session C: how the bot takes new data

**Your words:** "a) see if the bot mechanism is correctly designed to integrate it ... b) see how live mechanism would
integrate it c) list and prioritize each new data individually d)tackle one by one in terms of source seeking :
backtest history finding with data quality check AND how to retrive it live".

**What it did:**
- (a) A review card of how the bot takes extra data: 12 points, each tested on real files.
- (b) One live path for every series: its live values come from the same function that wrote its history.
- (c) A list of 41 kinds of data, ordered by one rule written before ranking.
- (d) It took 26 of them one by one: history, quality, when the value is available live.
- It built three new series that a strategy can read:
  - the price of leverage (the rate traders pay to borrow dollars, Bitfinex, from 2016);
  - the US 2-year and 10-year interest rates;
  - Wikipedia views for 8 coins.
- It merged its work with B's on one branch and proved it: 1,959 bot tests passed, 0 failed; same files.

**What it found:**

1. **7 defects in how the bot takes extra data.** All are fixed or designed. Example: with funding, the last day of
   every daily period was undercounted.

2. **The average trade size of Kraken's spot market does not match the perpetual's.** Yesterday's two trade-size
   strategies read the spot market's crowd. They can still trade live, with one more call per coin.

3. **Kraken's announced events** (its status page, from 2016): 132 on our coins, all announced ahead (10 hours on
   average). But half were moved after the announcement, and only 14 are network events: too few for now.

4. **A defect in the bot's engine, found by the lending-rate run.**
   - A veto (a condition that forbids trading) comparing a value with its own past ("the rate against its 90-day
     average") got too little history. It read 0 on every bar, with no error.
   - One idea could therefore never trade; the other traded as if the condition were not there.
   - 2 of 1,068 earlier strategies use such a veto.

5. **A trap in how components are rebuilt.** The automatic builder rewrites a component down to the next one, and
   deleted a shared value C had placed in between. Fixed for C's components; three older components have the same
   layout. C proposes one rule for the builder.

**My decisions:**
- I said yes to fixing the engine defect, as its own commit on its branch, for your approval. Its proof was not
  finished before the limit.
- I did not launch the Wikipedia run: only 5 of the 12 coins drawn have the data, and the usage limit was the scarce
  thing.

---

## Session D: free data on the web

**Your words:** "For data fetching i heard about cryptohftdata.com api but just fyi, i do not know if it fits our need.
Hotherwise a full web research on what is available for free should be needed."

**What it did:** it read and sampled each source, and measured it against Kraken's own figures.

**What it found:**

1. **cryptohftdata.com is free and exact,** with all 24 of our coins. But it only starts in June 2025, in hourly
   files, not live: too short to choose strategies.

2. **Our market, Kraken's perpetuals, opened in March 2022.** No history of it exists before.

3. **When another exchange can stand in for ours,** tested on predictions written first:
   - yes when a trader earns if the exchanges disagree: price, funding, the gap between perpetual and spot;
   - no when it counts what one exchange's own crowd does: buy or sell pressure, positions, open interest.

4. **The best free source for each kind:**
   - funding: Kraken's own, and before it Binance's archive;
   - trades, open interest, order book: Kraken's own history from 2022;
   - blockchain data: Blockchair;
   - announced events: Kraken's status page;
   - expected volatility: Deribit, from 2021.

5. **Nothing free and clean for token unlocks.** DefiLlama costs $300 a month and some of its dates are guesses.

**My decision:** I refused the paid DefiLlama.

**What only you can give:** your Kraken funding export (from 2022), to replace Binance's stand-in on the 9 coins where
it is poor.

---

## Session E: coins and workflow rules

**Your words:** "add their price file. We took time to fetch them, we store them." and "final coin are temporary list
so we can touch them".

**What it did:**
- A new final draw: ICP, CVX, QNT, MANA. The seed was written before the draw. The old final coins and APT, JASMY, BAT
  join the coins used for research.
- It stored the price files of the 25 coins fetched the night before (+170 MB). Existing files are unchanged.
- It fixed three gaps in the workflow's rules:
  - a run tests its own subject before its side discoveries;
  - a component refused for lack of data is asked again when the data code changes;
  - a strategy is retested when its data is corrected (none today).
- It made the 10 records session A was missing, with B's speed fix. A record now takes 4 minutes instead of 30 to 50.

**What it found:**

1. **Why v8's 5 reference tests fail:** one of v8's strategies was rerun on 15 December with the RSI fix. Today's
   record is right; the live file still follows the old one.
   - Option A: re-measure the live file (its size goes from 0.936 to 0.922).
   - Option B: keep the live file and rewrite the 5 tests.

2. **Why git is slow:** 1.67 million of the repository's 1.75 million files are the backtest's per-period folders.

3. **Its machine was taken back twice** while it waited idle on background jobs. Long jobs must run as tracked tasks.

**Its decision:** its own guard refused to overwrite the live portfolio file. That is right: option A is only a
proposal.

---

## Session F: the clean-up

**Your words:** "cleaning restructuring, standardization of the code ... ensure it only reflect the as-is features.
Plus checking and moving folder and code in a structured way. Ensuring the naming/convention/cards are clean."

**What it did:**
- It made 72 documents say only what is true of today's code. No code changed.
- It removed the 12 reasoning folders that were replaced, keeping their run records.
- An independent reviewer found 14 errors in its own changes; all are fixed. The cards' tests give the same results
  as before (531 passed, the same 5 known failures).

**What it found:**
1. Two faults in the reasoning layer, fixed the same night:
   - the direction did not pass the need on to its research run;
   - the judge silently read v8 when a portfolio file was missing.
2. 15 other faults, listed and not touched.

**Not done:** about 45 sentences in the cards the other branches change; the renames. Both wait for the merges.

**What it needs from you:** its proposed CLAUDE.md lines; one word for "the judge", which names three different things
today; whether `trading_principles.md`, which no step reads any more, stays.

---

## The research runs

**Your words:** "ok we can do it - we have a world of new brief to test here" and "After market rework, new research
session could be run as well, no ?"

| Run | Idea type | Ideas tested | Real and profitable |
|---|---|---|---|
| Average trade size (resumed) | the crowd's trade size | 20 | **2** |
| Statistical model (resumed) | a model fitted on the past | 30 | **5**, one family |
| Fast 4-hour (resumed) | quick ideas on 4-hour bars | 26 | **4**, likely one family |
| v8 direction (resumed) | cut v8's losses in its worst falls | 36 | 0 alone; **7 cut v8's losses in both periods (4 different effects)** |
| Strong and weak coins | the market layer | 19 | 0 |
| Market trend, coins moving together, leaders and laggards | the market layer | in progress | none so far |
| Funding (corrected), price of leverage, US rates | the new data | in progress | none so far |

**What was found:**
- A rush of crowd buying during a rise keeps rising.
- Buying a one-day fall in a choppy or rising market pays.
- A breakout or a strong up bar on heavy volume continues for 12 to 24 hours.

**Notes:**
- The market runs were blocked until 08:00 by B's broken test, then stopped by the limit.
- The price-of-leverage run was blocked by the engine defect. Its two ideas are being retested on fixed code.
- The test on unused dates did not run, by design: in this kind of run those dates lie inside the research years.

---

## What it all means
1. **Tonight's improvement is the way the portfolio is built, not new strategies.** The new rule earns more per dollar
   on the same strategies, coins and years. The final proof on new coins is still missing.
2. **Expect even less from v8 live:** +26 % a year honestly measured, not +68 %.
3. **The reasoning layer and the new rule fit together.** The direction finds strategies that cut v8's losses but do
   not pay alone; today's rules refuse them, the new rule takes one.
4. **The new research capabilities work, but each found a defect in shared code on its first run.** A first run on
   something new is also its test.
5. **The usage limit set the pace, not the budget:** three stops, 120 USD spent out of 220.

## What needs you
- **The real money question** at the top.
- **The new rule:** adopt it to build the next version (my recommendation), keeping v8 live until that version passes
  its own final test on a fresh, larger draw.
- **Approve or refuse each branch:**
  - session A's rule, judge and honest figures;
  - the market layer and the data work (one merged branch, item by item; not live before P3);
  - the speed fix;
  - the engine fix, once its proof is finished;
  - E's draw, price files and three rules;
  - F's clean-up.
- **v8's reference:** option A or B, once you confirm which file the host runs.
- **Git:** stop keeping the backtest's per-period files in git (keep each record's summary).
- **Your Kraken funding export**, if you have it.
- **GitHub still reports a critical security alert** on master.

Six runs still have budget left (about 100 USD in all).

---

## After the 11:40 reset: the final messages (added about 11:55 Paris)
Sessions A, B, C and E sent their final messages; they match what is above. What is new:

1. **v8's two honest figures (session A).** +26.3 % is v8 as it was built: its own rule for admitting a strategy (a
   box return above 0) on the strategies made before it. The night before's +33.6 % was today's admission rule on
   v8's candidates plus a few later strategies. Read +26.3 % as v8's figure.
2. **The engine fix is proven (session C).**
   - Its test fails on the old code and passes on the new.
   - Of 1,795 strategy configurations with a market-state reader, 1,791 are unchanged and 2 changed (2 could not be
     built, before or after).
   - The 90 strategies held by portfolios are unchanged; v8's files are the same (46 of 46).
   - The 2 old configurations that change were both refused at step 6 and are held by no portfolio.
3. **A rule for you (session C, topic 77):** today, a calculation that lacks its history gives a silent 0. C
   recommends one rule: no value, the bot holds, and it is counted.
4. **The builder's instructions now say the other coins can be read (session B).** Asked again, it built "the share
   of coins that rose over the period", which a market run needed.
5. **A condition for live (session B):** before a portfolio trades a strategy that reads the other coins, that
   strategy's research record must be remade on the portfolio's own coins (its "market" is the list it reads).
6. **A fault in the loop (leaders run):** when the usage limit refuses the component step, the loop stops with "no
   idea left" instead of asking again. Not fixed.

**The runs, at the stop:**

| Run | Ideas | Backtested | Real and profitable | USD spent / left | What is not tested yet |
|---|---|---|---|---|---|
| Market trend | 16 | 11 | 0 | 16.87 / 3.13 | 5 ideas wait for a component (now buildable) |
| Coins moving together | 7 | 2 | 0 | 5.01 / 14.99 | **the core of the theme** (broad falls, broad rises): its component is built, 4 ideas unblocked |
| Leaders and laggards | 9 | 2 | 0 | 3.9 / 16.1 | 7 ideas; "the leaders' own move" now built |
| US rates | 6 | 6 | 0 | 7.4 / 12.6 | 2 records to retest (made with the engine defect), 1 cut mid-test |
| Price of leverage | 2 | 1 retested | not judged yet | 5.31 / 14.69 | the fix works (0 trades before, 6,231 after); both ideas still need their verdict |
| Funding (corrected) | 10 | 6 (3 read the funding) | 0 | 5.65 / 14.35 | **the theme's claim** (funding against its own past): 4 ideas wait for that one component |

Two run sessions call the stop "the weekly limit". If so, the runs' own model calls may stay refused after today's
reset. I do not know yet; the next run that makes a model call will tell.
