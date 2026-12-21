# A1221: fill the data, then rerun the fresh dates (session A, 2026-12-21)

The operator's choice (2026-12-21, through the designer): **"fill the data first, then rerun fresh dates"**, option (a)
of `A1220_NEXT_VERSION_RUN.md` section 6. Branch `a1221-fill-and-fresh-dates`, from `2f8c9a6fe52`. Nothing here
touches the live file (`trading-bot/portfolios/v8_24coins/portfolio.json`).

## 1. The fill (written before it starts)
**Purpose:** the hourly, 4-hour and daily Kraken files of the 25 portfolio coins (the common records' coins) carried
from their last row (hourly and 4-hour 2026-11-17, daily 2026-11-26) to **2026-12-20**, the last finished UTC day when
the fill starts, by the files' own source and the existing tools, so that every strategy of v27 and v24 can be read on
the same fresh dates.

**How** (`a1221_fill_and_fresh_dates/fill.py`; the tools' functions imported unchanged, nothing in `trading-bot/`
changed but the data files and `coverage.yaml`):
- hourly: Kraken's public Trades made into hourly bars (`extend_kraken_hourly.trade_bars`, `row`). The tool checks a
  coin's trades against the archive's last published day before using them; no archive quarter is published after
  2026-11-17, so the same check (`same`: prices equal, volume within 1e-9, trade count equal) is made against the
  file's own last day, itself written from the trades and checked against the 2026Q3 archive. On **ETH, XRP and LTC**
  the check covers 3 days (72 hours), as BTC and ZEC were checked on 2026-12-20. A coin whose check differs gets nothing.
- 4-hour: rebuilt from the hourly file by `derive_kraken_bars.derive`. Checked before the fill: re-deriving today's
  hourly files gives the 25 stored 4-hour files byte for byte, so the rebuild can only add rows.
- daily: `extend_kraken_daily.extend` (Kraken's public daily candles; days present must have equal prices).
- proof that no row changed: every file must start with its bytes at `2f8c9a6fe52`, checked before each commit
  (`fill_proof.json`), and `git diff --numstat 2f8c9a6fe52` shows 0 deleted lines per file.
- one commit per coin; a tracked background task; the order: the daily files (a minute), then the hourly coins from the
  fewest trades to the most (BTC last, about 2.5 hours).

**Expected outcomes:**
- **F1:** every coin's check is equal; the 25 coins' hourly and 4-hour files reach 2026-12-20, the daily files too;
  about 6 to 7 hours (the estimate of `A1220_NEXT_VERSION_RUN.md`: 15,100 calls).
- **F2:** one or more coins' check differs: those coins are not filled; the fresh-dates window of a strategy reading
  them stays at 2026-11-17 (the forward record's rule: the last day every file read covers).
- **F3:** Kraken refuses or slows the calls (its rate limit): the fill stops part way; the coins done are committed and
  the rest resume from the saved progress.

**Why this can't leak:** only finished days are written (2026-12-20 was finished when the fill started); an hourly
bar holds only its own hour's trades and is stamped with the hour's start; a 4-hour bar holds only its four hours; the
engine hands each bar's decision the rows up to that bar.

**What happened: F1.** 09:48 to 16:09 UTC (6 h 20 min, the task stopped three times by its 2-hour limit and resumed
from the saved progress, nothing lost).
- daily: the 25 coins, 24 days each (2026-11-27 to 2026-12-20); on every coin the 696 days present were equal
  (`039f65ce350`).
- hourly and 4-hour: the 25 coins, 792 hours each (2026-11-18 00:00 to 2026-12-20 23:00; LDO 779: 13 hours with no
  trade, no row, as the file already had: 29 such hours from 2026-08-01 to 11-17); every check 0 differences (24 hours each; 72 hours on ETH, XRP and LTC). One commit per
  coin, `42182e64659` (GRT) to `1c9f0f4824f` (PEPE). PEPE was left out of the first launch by a mistake in the coin
  list, seen at the check and filled last.
- new last row: **hourly 2026-12-20 23:00, 4-hour 2026-12-20 20:00 (the bar of 20:00 to 24:00), daily 2026-12-20**, on
  the 25 coins.
- proof: the 75 files each start with their bytes at `2f8c9a6fe52`; `git diff --numstat 2f8c9a6fe52 -- trading-bot`:
  76 files (the 75 and `coverage.yaml`), 25,637 lines added, 0 deleted; no other file in `trading-bot/` changed.
- not done: the other coins with Kraken files (not in the portfolio); the rerun comes first.

## 2. The rerun (after the fill)
v27 and v24, every strategy, by `a1220_next_version/fresh_dates_test.py --name fresh_dates_2026-09-01_filled`, on
the window the forward record gives (the last complete day every file the version reads covers). The expected outcomes
are those of `a1220_next_version/fresh_dates_expected.md` (commit `e431d550708`, written before the first run),
unchanged. The daily strategies' days to 2026-11-17 are read a second time (the first run, 2026-12-21).

**What ran** (2026-12-21, 16:16 to 17:44 UTC, the two versions side by side): the window's last day by the forward
record's rule, **2026-12-20** for both (the last complete day every file they read covers: hourly to 23:00, 4-hour to
20:00, daily to 12-20, the 25 coins); the record holds **110 days, 2026-09-01 to 2026-12-19** (the window's last day
waits for the next update). Every strategy ran: v27 37 of 37 (26 daily, 3 four-hourly, 8 hourly), v24 18 of 18
(13, 1, 4), on the 25 coins. Folders: `orchestration/combine/final_tests/fresh_dates_2026-09-01_filled/<version>/`
(committed); the engine's records `04_backtest/fresh_dates_2026-09-01_filled/` (local, 25 MB each). The numbers below:
`runs/a1221_fill_and_fresh_dates/reading.py`.

## 3. The reading

**Warnings first.**
1. **110 days decide little.** A Sharpe over 110 days has an error of about 1.8 (one standard error, √(365/110)). The
   two versions move together (their days' correlation 0.91: v24's strategies are mostly v27's too), so the *gap*
   between them is measured better, about 0.8; the gap found (0.91) is about one error: not a difference the dates
   can affirm.
2. **The two versions do not hold the same size.** v27's weights add to 1.0, v24's to 2.137: v24 holds 2.1 times the
   exposure, so its return and its worst fall are 2.1 times larger for the same bets. The Sharpe does not depend on
   size; the returns are compared at the same size below.
3. **Not all of these days are fresh to everything.** The daily strategies' days 2026-09-01 to 11-25 are read a second
   time: the first run (this morning, `A1220_NEXT_VERSION_RUN.md` section 6) read them; recomputed here from the new
   charts, 86 of 86 days equal, for both versions (largest gap 5e-11), so the fill changed nothing there. The
   per-strategy unseen-date test (`unseen_2026`) had read each strategy, alone, to 2026-11-17. Days fresh to every
   reading: 2026-11-26 to 12-19 (24 days) for the daily strategies, 2026-11-18 to 12-19 for the hourly and 4-hour ones
   read as a portfolio.
4. One stretch only: the coins fell 17.9 % (worst fall 48.7 %); a rising stretch is not in it.

**Which expected outcome happened: F2** (within 1 of Sharpe of each other: the dates cannot tell them apart yet). Not F1
(v27 is not above), not F3 (below by 0.91, not by more than 1), not F4 (both above 0 and above holding). The stated
expectation was F2 with v27's worst fall shallower: **both happened** (v27 −0.85 %, v24 −3.47 %; −1.63 % at v27's size).

**The two versions side by side** (110 days, 2026-09-01 to 2026-12-19):

| | Weights add to | Return | Sharpe | Worst fall | Yearly return at a 20 % fall |
|---|---|---|---|---|---|
| v27 | 1.000 | +0.64 % | 0.86 | −0.85 % | 42 % |
| v24 | 2.137 | +4.96 % | 1.77 | −3.47 % | 135 % |
| v24 at v27's size (÷ 2.137) | 1.000 | +2.33 % | 1.77 | −1.63 % | (same) |
| Holding the 25 coins | | −17.89 % | −0.66 | −48.67 % | |

(The last column, the yearly return scaled to a 20 % worst fall (`update.at_fall`), is the one F1 names; on 110 days a
worst fall under 4 % makes it a ranking aid, not a forecast: it ranks the versions as the Sharpe does.)

**Corrected 2026-12-21 (the designer's review):** the yearly return at a 20 % fall was first computed as the yearly
return × 0.20 / the worst fall; it is now the project's measure, `at_fall` (`orchestration/combine/helper/update.py`:
the scale that gives a 20 % worst fall on the daily returns, then the scaled returns compounded), in `reading.py`
and `compare.py`. The figures changed (v27 50 % → 42 %, v24 101 % → 135 %, v8 183 % → 356 %), the ranking did not. On
110 days, with worst falls of 1 to 4 %, this score scales a short record up many times: a ranking aid, not a forecast.

**Per bar size** (each part: its strategies at their own weights, what the part added to the portfolio's day):

| | v27 weight | v27 return | v27 Sharpe | v27 worst fall | v24 weight | v24 return | v24 Sharpe | v24 worst fall |
|---|---|---|---|---|---|---|---|---|
| daily (v27 26, v24 13) | 0.676 | +0.84 % | 1.49 | −0.63 % | 1.574 | +1.96 % | 1.12 | −1.99 % |
| 4-hour (3, 1) | 0.049 | −0.02 % | −0.21 | −0.31 % | 0.091 | +0.55 % | 1.68 | −0.68 % |
| hourly (8, 4) | 0.275 | −0.18 % | −0.78 | −0.35 % | 0.473 | +2.45 % | 2.46 | −1.39 % |

**By stretch** (the first run's 86 days, then the 24 new ones):

| | To 11-25 (86 days) | After 11-25 (24 days) |
|---|---|---|
| v27 | +1.09 %, Sharpe 1.71, fall −0.85 % | −0.45 %, fall −0.47 % |
| v24 | +6.49 %, Sharpe 2.64, fall −2.73 % | −1.44 %, fall −1.93 % |
| Holding | −12.06 %, fall −39.7 % | −6.63 %, fall −17.8 % |

**What it says, plainly.**
- Both versions earned a little while the coins lost 18 %; both lost a little in the last 24 days, while the coins
  lost 6.6 %.
- v24 did better on these dates, Sharpe 1.77 against 0.86, but the gap is within what 110 days cannot separate (F2).
- Where the gap comes from: the **hourly and 4-hour strategies**. In v27 they lost a little (about −0.20 % together, 32 %
  of its weight); in v24 they earned about +3.0 % (26 % of its weight), with the best Sharpe of any part (2.46). The daily parts
  are close (v27 1.49, v24 1.12). These are the strategies the first run could not read.
- v27's fall is shallower, at the same size too (−0.85 % against −1.63 %), as on every reading so far.

**What 110 days can and cannot tell.** They can tell that neither version lost money in a falling stretch (both far
above holding), and that v27's falls stay shallower. They cannot tell which version pays more: the Sharpe gap is about
one error. Nor can they tell whether the hourly parts' difference is the strategies or the stretch: 8 and 4 strategies,
110 days. The same command each month adds the new days; at about a year the error of the gap falls to about 0.4.

Nothing here touched the live file (`trading-bot/portfolios/v8_24coins/portfolio.json`).

## 4. v8, the live portfolio, on the same fresh dates (written before its run)
The designer, 2026-12-21 20:17 UTC (the operator: "Ok to run v8").

**(a) Purpose:** v8, the portfolio the bot trades, against v24, the better of the two newest versions on these dates
(section 3), on the same test: the same runner (`a1220_next_version/fresh_dates_test.py v8 --name
fresh_dates_2026-09-01_filled`), the same 25 coins, the same window by the forward record's rule (2026-09-01 to
2026-12-19, the last day 12-20 waiting), into `orchestration/combine/final_tests/fresh_dates_2026-09-01_filled/v8/`.

**What is run, against the live file.** The runner freezes the research version v8
(`orchestration/combine/portfolios/v8/portfolio.json`, built 2026-12-02, commit `9a7343d93dd`). The live file
(`trading-bot/portfolios/v8_24coins/portfolio.json`, read only, not written) holds the same 15 strategies at the same
weights (checked strategy by strategy; the weights add to 1.9694 in both). What the live file adds is not in this test:
its 24 coins (19 of the 25 here, plus XLM, SOL, UNI, LINK, SHIB; without ONDO, PEPE, SUI, TAO, XMR, ZEC), its size
0.9357, its coin factors (0.77 to 1.43), its stop at a 40 % fall and its leverage cap of 3. The test compares the
portfolio rules' choices on equal coins; the size is answered by comparing at the same size.

**Measured before writing:** v24 holds all 15 of v8's strategies (v8 is v24 less 3), at nearly the same weights (v8's
0.1 is v24's 0.0909 on 11 of them; 0.125 against 0.1111; 0.1111 against 0.0909; equal on 3). v24's 3 others: two daily
(`122-02.d1_concentrated-fall-of-real-size`, 0.1111; `103-02.g1.d1.b1_wide-day-lift-more-coins`, 0.0909) and one
hourly (`028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers`, 0.0909). So v8 against v24 reads what these 3
add. v24's results (section 3) are known as this is written; v8's and the 3 strategies' own are not computed. v27 shares
9 of v8's 15. The 15 strategies' charts here should equal those of v24's run (same plans, coins and window): checked.

**(c) Which days are fresh to v8.**

| What was chosen | When | From data up to |
|---|---|---|
| Its 15 strategies (steps 3 to 6 on the folds, 2018 to 2025; admitted on their common records) | v8 built 2026-12-02 | 2026-08-31 (the common records' windows, `research_2016.json`, last window w32) |
| Its weights (rule 5: 1 / the number of strategies in the most crowded box; the boxes from the same records) | 2026-12-02 | 2026-08-31 |
| The 25 coins of this test (the common records' coins) | before v8 | not chosen on prices after 2026-08-31 |
| The live 24 coins (topic 69: the coins the strategies were tested on, less the exclusions and FET) | 2026-12-08 | the final test on fresh coins (research windows to 2026-08-31) and the venue's list |
| The live sizing (size, coin factors) | 2026-12-08 | volatilities and a worst fall of past research records |

No rule that built v8 read a day of this window. **But 10 of its 15 strategies were run alone on 2026-01-01 to
2026-11-17** by the per-strategy unseen-date test (`unseen_2026`, committed 2026-11-23 to 11-26, before v8 was built);
v8's five rules do not read its verdicts, and `common/unseen_dates.md` forbids choosing by them, but the results were in
the repository. So: 2026-09-01 to 11-17 are fresh to v8's rules and not to 10 of its strategies read one by one; **days
fresh to every reading: 2026-11-18 to 12-19 (32 days)**, given apart. The bot has traded v8 since 2026-12-09 (its live
record, on its 24 coins): not read here.

**(b) Expected outcomes**, v8 against v24, each metric won by one of them:

| Metric | Wins |
|---|---|
| M1 Sharpe | the higher |
| M2 yearly return scaled to a 20 % worst fall | the higher |
| M3 return at the same size (each version's daily returns ÷ the sum of its weights: 1.9694 for v8, 2.137 for v24) | the higher |
| M4 worst fall at the same size | the shallower |

| # | Outcome | Reading |
|---|---|---|
| G1 | v8 wins M1 to M4 | the 3 strategies v24 adds cost on these dates: on them, the live portfolio was the better choice |
| G2 | v24 wins M1 to M4 | the 3 strategies paid on these dates: v24 was the better choice |
| G3 | split: the metrics each wins named | the 3 strategies changed the balance of return and fall, not the result's sign |

Next to each version, against holding the 25 coins on the same days: its return above holding's (yes / no), its Sharpe
above holding's (yes / no). As a warning beside the result, not an outcome: the error on the Sharpe gap (from the
correlation of the two versions' days); and the same four metrics on the 32 days fresh to every reading.

**My expectation: G2 by a small gap** (Sharpe within 0.3 of each other): 15 of 18 strategies shared at nearly equal
weights, so the versions' days will be close to identical (correlation above 0.95); one of the 3 is hourly, and v24's
hourly part was its best (section 3), which may be that strategy's doing or the 3 others'; I do not know which.

## 5. The reading of v8 (2026-12-21, run 20:24 to 20:51 UTC; numbers: `a1221_fill_and_fresh_dates/compare.py`)
v8 ran whole: 15 of 15 strategies, 25 coins, 110 days, 2026-09-01 to 2026-12-19. Its 15 charts are byte-identical to
the same strategies' charts in v24's run (15 of 15), and its 9 shared with v27 to v27's (9 of 9): the engine gave the
same strategy the same result in all three runs.

**Warnings first.**
1. **The gap is real arithmetic, its cause is three strategies.** v8 is v24 less 3 strategies at nearly the same
   weights; the versions' days are almost the same series (correlation 0.983), so the error on the Sharpe gap is about
   0.34, and the gap found (+0.69) is about 2 errors: the clearest difference of these readings, and still 110 days in
   one falling stretch, decided by 3 strategies' results.
2. **This is not the live bot.** The same strategies and weights as the live file, on the 25 research coins, without
   the live sizing (size 0.9357, coin factors, the 40 % stop, the leverage cap) and on 19 of its 24 coins.
3. **Not every day is fresh to every reading.** No rule that built v8 read a day after 2026-08-31, but 10 of its 15
   strategies were run alone to 2026-11-17 before v8 was built. On the 32 days fresh to every reading (11-18 to 12-19)
   the Sharpe has an error of about 3.4 on its own and the gap's error is about 2.8 (correlation 0.65 there): those days
   can rank nothing. Their yearly return at a 20 % fall is negative for every version (v8 −83 %, v24 −86 %, v27 −93 %: a month's
   loss scaled up and compounded): not a ranking.
5. The yearly return at a 20 % fall (`update.at_fall`; corrected after review, see section 3's note: 183 → 356 % for
   v8, 101 → 135 % for v24, 50 → 42 % for v27, the ranking unchanged) scales 110 days with falls of 1 to 3 % up to a
   20 % fall: a ranking aid, not a forecast.
4. The Sharpe of the 32 days is computed with no 60-day minimum (the forward record would say "too few days").

**Which expected outcome happened: G1, v8 wins M1 to M4** (not my expectation, G2: the 3 strategies did not pay).

| Every day (110) | Weights add to | Return | Sharpe | Worst fall | Yearly at a 20 % fall | Return at size 1 | Worst fall at size 1 | Above holding: return / Sharpe |
|---|---|---|---|---|---|---|---|---|
| **v8** | 1.9694 | +6.56 % | **2.46** | −2.56 % | **+356 %** | **+3.31 %** | **−1.31 %** | yes / yes |
| v24 | 2.1372 | +4.96 % | 1.77 | −3.47 % | +135 % | +2.33 % | −1.63 % | yes / yes |
| v27 | 0.9998 | +0.64 % | 0.86 | −0.85 % | +42 % | +0.64 % | −0.85 % | yes / yes |
| Holding the 25 coins | | −17.89 % | −0.66 | −48.67 % | | | | |

| The 32 days fresh to every reading | Return | Sharpe | Worst fall | Return at size 1 | Worst fall at size 1 | Above holding: return / Sharpe |
|---|---|---|---|---|---|---|
| v8 | −1.00 % | −5.21 | −1.46 % | −0.51 % | −0.74 % | yes / no |
| v24 | −1.85 % | −6.02 | −2.43 % | −0.87 % | −1.14 % | yes / no |
| v27 | −0.69 % | −6.70 | −0.70 % | −0.69 % | −0.70 % | yes / no |
| Holding | −15.54 % | −2.39 | −24.58 % | | | |

On those 32 days v8 still wins the four metrics against v24; all three versions lost a little while the coins lost
15.5 %; their Sharpe is below holding's only because a small, steady loss has a worse Sharpe than a large, jagged one.

**Where the gap comes from: v24's 3 strategies not in v8**, each at its v24 weight:

| Strategy | Bar | Weight in v24 | Return | Sharpe | Worst fall |
|---|---|---|---|---|---|
| 122-02.d1_concentrated-fall-of-real-size | 1d | 0.1111 | −0.33 % | −0.82 | −0.80 % |
| 103-02.g1.d1.b1_wide-day-lift-more-coins | 1d | 0.0909 | +0.11 % | 0.55 | −0.26 % |
| 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers | 1h | 0.0909 | −0.51 % | −1.46 | −1.33 % |
| The three together | | 0.2929 | −0.73 % | −1.08 | −2.15 % |

Two of the three lost; the hourly one most. So v24's strong hourly part (section 3) was not that strategy's doing: it
came from the 3 hourly strategies v8 also holds.

**v8 per bar size and by stretch:**

| v8 part | Weight | Return | Sharpe | Worst fall |
|---|---|---|---|---|
| daily (11) | 1.4694 | +2.61 % | 1.51 | −1.97 % |
| 4-hour (1) | 0.1000 | +0.60 % | 1.68 | −0.75 % |
| hourly (3) | 0.4000 | +3.27 % | 3.95 | −0.54 % |

To 11-25 (86 days): +7.29 %, Sharpe 3.11, worst fall −2.56 %. After 11-25 (24 days): −0.68 %, worst fall −1.05 %.

**What it says, plainly.** On these 110 days the live portfolio's strategies did better than v24 and v27 on every
metric: Sharpe 2.46 against 1.77 and 0.86, and, at the same size, more return (+3.31 % against +2.33 % and +0.64 %)
for a fall between the two (−1.31 %; v27's −0.85 % is the shallowest). v24's 3 additions cost 0.73 %. All three
versions earned while the coins fell 18 %, and all three lost a little in the last month. What it cannot tell: whether
the 3 additions are weak strategies or had a bad stretch (3 strategies, 110 days); and how the live bot itself did,
with its own coins and sizing (its live record, from 2026-12-09, is the place for that).

Nothing here touched the live file.
