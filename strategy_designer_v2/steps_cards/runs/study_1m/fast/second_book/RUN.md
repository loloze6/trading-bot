# Dig 11: `second_book`, do ideas written FOR other markets pay, unlinked to the bot? (started 2026-12-24, 18:25 Paris)

A second book as good as the bot and unlinked to it is the lever worth most (finding 45). Tried before: the trend rule on 8 markets (finding 21) and the bot's own strategies (finding 51). Here: ideas published for stock indices, metals, oil and currencies.

## The closed list, written and committed before any price is fetched
Rule as published; nothing tuned. "Listed" = the bot's exchange has it: gold, silver, copper, WTI, Brent, gas, S&P 500, Nasdaq 100 (finding 21).

| # | Idea, source | Why it should pay | Rule | Markets | Filled |
|---|---|---|---|---|---|
| 1 | Short fall in a rising index. Connors, Alvarez, *Short Term Trading Strategies That Work*, 2008 | forced and frightened sellers pay whoever buys | close above its 200-day average and 2-day RSI under 5: buy; out when the close is above its 5-day average | SPY QQQ | next open |
| 2 | Weak or strong close. Pagonidis, *The IBS Effect*, 2013 | the last sellers of the day push too far | (close - low) / (high - low): 0.2 or less, long one day; 0.8 or more, short one day | the 10 stock funds | next open |
| 3 | Turn of the month. Lakonishok, Smidt 1988; McConnell, Xu 2008 | pay and pension money comes in then | held over the last trading day of the month and the first three of the next | the 10 | close, date known |
| 4 | Night against day. Cliff, Cooper, Gulen 2008 | those who hold overnight are paid for the news they cannot trade | bought at each close, sold at the next open | SPY QQQ | close and open |
| 5 | Trend. Moskowitz, Ooi, Pedersen, *Time Series Momentum*, 2012 | investors adjust slowly, then follow | each month end: long if the past 12 months earned more than the bill rate, else short; size 40 % / its own yearly swing (weights falling with a 60-day centre) | all 26 | next open |
| 6 | Less when it swings. Moreira, Muir, *Volatility-Managed Portfolios*, 2017 | the swing rises, the reward does not | each month end: size proportional to 1 / the variance of the month's days (no cap; the scale is one constant, it changes no Sharpe) | the 10 | next open |
| 7 | Gold in autumn. Baur, *The autumn effect of gold*, 2013 | jewellery season, and cover against autumn falls of stocks | held in September and in November | GLD | close, date known |
| 8 | Stocks in winter. Bouman, Jacobsen, *The Halloween Indicator*, 2002 | holidays, less risk taken in summer | held from the end of October to the end of April | the 10 | close, date known |
| 9 | The same month of past years. Keloharju, Linnainmaa, Nyberg, *Return Seasonalities*, 2016 (first version 2013) | seasons of supply and demand return | each month end, in each of two groups (13 raw materials; 8 countries): long the 3 whose coming calendar month was best on the past 5 to 20 years, short the 3 worst; the two groups half each | 21 | next open |
| 10 | Last year's winners. Asness, Moskowitz, Pedersen, *Value and Momentum Everywhere*, 2013 | slow news | each month end, in each of the same two groups: size by rank of the past 12 months without the last, long and short alike | 21 | next open |
| 11 | Before the Fed. Lucca, Moench, 2011 (journal 2015) | the wait for news is paid | held from the close before a scheduled announcement to that day's close | SPY | close, date known |
| 12 | Carry. Koijen, Moskowitz, Pedersen, Vrugt, *Carry*, 2013 (journal 2018), the timing form | the higher rate is not lost on the price | each month end: long a currency whose rate is over the US one, else short; rates of the month before | FXE FXB FXF | next open |

The 10: SPY QQQ IWM EWJ EWG EWU EWZ FXI EWY EWA. The 21: 13 raw materials (GLD SLV CPER USO BNO UNG PPLT PALL CORN WEAT SOYB UGA DBB) and 8 countries (the 10 without QQQ and IWM).
**Not in it, and why:** carry of raw materials and of stock indices (the price of later deliveries, and the countries' own rates against their dividends, are not in free data for these funds); ideas inside the day (no free minutes over many years).

**13, the whole book:** the 12 together, equal risk (each over its usual swing, `size/mix.py`'s `swing`, known the day before), those that fail included. One more variant, counted; several weak unlinked gains may do what none does alone.

## Prices and accounts
- `elsewhere/`'s 26 funds and rules: Yahoo, adjusted for dividends and splits; New York's days; a day without volume keeps the last close. From each fund's first day (SPY 1993) to **2021-12-31; nothing later is fetched** until an idea passes.
- Earned: the move less the 3-month US bill, which a long pays and a short receives. **9 bps a side** on each change of the wanted size. Equal shares over the markets of the idea that have a price that day.
- **Fill.** A rule that reads the day's close is filled at the NEXT OPEN (the brief); a rule that reads only the calendar is filled at the close, its date being known long before. The other fill is shown beside.
- Fed dates: the Federal Reserve's own pages, scheduled meetings only, last day of the meeting; the meeting of March 2020 was called off three days before: no trade. Rates of the euro, pound and franc: the Swiss National Bank's monthly table.

## Marks, before
1. **To 2021:** after costs, t 2.5 or more over all days since the idea could first act (days out of the market count, as 0). The 13th: t 2.9. Chance alone gives one of the 12 a t of 2.5 about 7 times in 100.
2. **After its publication** (from the January after the first public version, to 2021): Sharpe above 0. Named year: 2008, 2013, 1988 (all days here are after), 2008, 2012, 2017, 2013, 2002, 2013, 2013, 2011, 2013.
3. **It can be held:** on the listed markets alone (SPY and QQQ for the stock ideas) its Sharpe is above 0 and at least half that of all its markets. If not: a fact, not a candidate.
4. **Then only, once: 2022-01 to 2026-08**, after the study session's yes: Sharpe above 0; link with the bot (7-day sums) under 0.2; beside the bot by `size/mix.py`'s rule (bot 2 parts, new 1 part) Sharpe +0.2.
**Shown, deciding nothing:** what is left once the link with holding the same markets is taken out, with its t (an idea that only holds rising stocks is not a skill); by stretch; the other fill; 5 % a year more on longs; double cost; the two factors (gain a dollar traded x account traded a day); link with the bot 2018-09 to 2021.

## Expected
- 3, 5, 6, 8: Sharpe 0.2 to 0.5, t 1 to 2.4, mostly the rise of stocks for 6 and 8. 1: about 0.5, t about 2. 11: t about 2, weaker since 2011.
- 2: earns before costs, dies at 9 bps a side and a night late. 4: dead by cost (two trades a day, 18 bps, for 3 to 4 earned). 7, 9, 10, 12: under 0.3.
- The 13th: Sharpe 0.3 to 0.7. **Most likely no idea passes the four marks; one passing mark 1 is as far as I would bet.**
- WRONG if two or more pass mark 1, or if 4 earns after costs.

## On the record, before any figure
- While checking the published rules (17:25 to 17:35 UTC), results of others were seen: a site says idea 2 went on after 2013 and to 2026 in its own test; a paper says idea 7 turned into a winter effect; two papers say idea 11 is weaker and earlier since 2011. The list is as it would have been: the brief named most of them; no rule was changed for it.
- Idea 2's thresholds differ between sources; the author's own text says 0.2 and 0.8, used here. Idea 1: the book has several rules; this is the one widely quoted from it (entry under 5, out over the 5-day average).
- Known already from finding 21 and 51: the trend rule at three lengths on 8 markets, 0.46 to 2021 and -0.05 since; holding funds, 0.25. Idea 5 is close to it.
- Limits: funds are not the perpetuals (hours, funding, roll); funds alive today; opens of the 1990s are less sure than closes.

Why this can't leak: every rule was fixed by its publication; a size decided at a close reads closes to that day and is filled later, or reads the calendar only; `second_book.py test` changes the future and checks that no earlier size moves; nothing after 2021-12-31 is fetched.

## First reading, to 2021-12-31 (2026-12-24, evening): two of 13 pass marks 1 to 3, none helps the bot on these years
Full table: `second_book.md`. All after 9 bps a side; error of a Sharpe about 0.19 over 29 years, 0.25 over 16.

| Idea | Sharpe | t | t before costs | After its publication | On the listed markets | t left once holding is out | Marks |
|---|---|---|---|---|---|---|---|
| **5 trend, 26 markets** | 0.52 | **2.77** | 2.92 | 0.51 | 0.51 | 2.6 | **1, 2, 3** |
| **8 stocks in winter** | 0.49 | **2.62** | 2.69 | 0.47 | 0.45 | 1.4 | **1, 2, 3** |
| 6 less when it swings | 0.54 | 2.88 | 3.09 | **-0.17** | 0.61 | 1.9 | 1, 3 |
| 1 short fall in a rising index | 0.44 | 2.35 | 3.02 | 0.27 | 0.44 | 1.6 | 2, 3 |
| 3 turn of the month | 0.34 | 1.84 | 3.14 | 0.34 | 0.22 | 1.0 | 2, 3 |
| 11 before the Fed | 0.21 | 1.12 | 3.43 | -0.09 | 0.21 | 0.7 | 3 |
| 10 last year's winners | 0.17 | 0.78 | 0.99 | -0.25 | 0.26 | 0.8 | 3 |
| 7 gold in autumn | -0.02 | -0.07 | 0.11 | -1.13 | -0.02 | -1.1 | none |
| 12 carry (3 currencies) | -0.30 | -1.20 | -1.12 | -0.17 | not listed | -1.2 | none |
| 9 same month of past years | -0.60 | -2.44 | -1.68 | -0.57 | -0.26 | -2.7 | none |
| 2 weak or strong close | -0.83 | -4.46 | 2.99 | -1.10 | -0.43 | -4.6 | none |
| 4 night against day | -2.98 | -16.0 | 5.09 | -2.93 | -2.98 | -20.9 | none |
| 13 the whole book | -0.70 | -3.76 | | | | -6.3 | none |

- **Against what was expected: wrong on the count.** Three pass mark 1 (one at most was expected). Idea 4 is dead by cost, as expected.
- **What kills most of them is the cost, not the idea:** before costs, ideas 1, 2, 3, 4, 6 and 11 have a t of 3 to 5. The night (4) earns 2.2 bps a dollar traded and pays 9. The three that pass mark 1 trade 0.8 to 3 % of the account a day.
- **The 13th fails because it holds the dead ones too**, at equal risk; it was written so and is not made again without them.
- Two factors: trend 175 bps a dollar traded x 3.0 % of the account traded a day = 0.05 % a day; winter 342 bps x 0.8 % = 0.03 %, at size 1.
- **Links with the bot, 2018-09 to 2021: 0.10 (trend), -0.01 (winter).** Unlinked, as hoped.
- **But too weak to help it.** `size/mix.py`'s rule, 2018-11 to 2021: the bot 2.97, with the trend 2.76, with winter 2.68. With the bot counted 2 parts, an unlinked bet leaves the Sharpe where it is only if its own is 0.24 times the bot's: 0.70 on these years, about 0.4 since 2022 (the bot near 1.75);
  for the +0.2 of mark 4 it needs about 0.85. An idea truly worth 0.5 shows 0.85 or more over 4.7 years about 1 time in 4.
- **Winter is mostly holding stocks half the year:** once holding is out, t 1.4. The trend is not (2.6).
- **Checked:** `check.py`, separate code day by day from the raw prices: same Sharpes, largest daily gap 5e-7. No size sees the future (3 dates). Fed dates: 8 a year, 7 in 2020.
- Seen after, not used: idea 2 filled at the same close it reads would have 0.46 for -0.83; one cannot know the close and trade on it, except with a price a few minutes before.


## The one reading of 2022-01 to 2026-08, idea 5 alone: it FAILS, the dig is closed (2026-12-24, evening)
The study session said yes for ONE idea, the trend; winter stocks stay unread (t 1.4 once holding is out). Rules in `final.py`, committed before the run. **Not a fully blind reading:** its cousin on 8 markets was known to give -0.05 on these years (finding 21). Count: 13 variants, 1 reading of 2022 on.

| 2022-01 to 2026-08, after 9 bps a side | The 26 markets (the mark) | The 8 listed (shown) | The bot |
|---|---|---|---|
| **Sharpe (error)** | **0.18 (0.47)** | 0.47 (0.51) | 1.77 |
| 2022 / 23 / 24 / 25 / 26 | 0.35 / -1.44 / -0.14 / 0.98 / 1.09 | 0.22 / -1.12 / 0.31 / 1.44 / 1.63 | |
| with 5 % a year more on longs | -0.20 | 0.19 | |
| Two factors | 28 bps a dollar x 3.9 % of the account traded a day = 0.011 % a day | 152 bps x 2.5 % = 0.038 % | |
| Months when coins fall (26), % at a 10 % yearly swing (error) | -0.06 (0.50), 16 above 0 | | +0.06 (0.29), 13 above 0 |
| flat (16) / rise (14) | +0.28 (0.70) / +0.38 (0.79) | | +0.64 (0.48) / +5.02 (1.01) |

| Mark 4 | Asked | Found | |
|---|---|---|---|
| Sharpe | above 0 | 0.18 | yes |
| Link with the bot, 7-day sums | under 0.2 | 0.08 | yes |
| Beside the bot (`size/mix.py`) | +0.2 | **1.77 to 1.60: -0.17** | **no** |

- As expected (-0.2 to 0.4, the +0.2 not met). Its gain, before costs, came from raw materials (+20 % in all at size 1); currencies -5, stocks +2.
- **What it does not say:** with an error of 0.47, 0.18 tells neither a dead idea nor one truly worth 0.5. Even 0.5 would have been what one expects of a true one and would have proved nothing. What is sure is the size: at 0.2 to 0.5 it cannot lift a bot at 1.77 (it needs 0.42 to leave it where it is, 0.86 to add 0.2, counted 1 part for 2).
- The 8 listed look better (0.47). It was written as shown only, it rests on 2025 and 2026, and 5 % a year on longs leaves 0.19: not a second candidate.
- In months when coins fall it earns nothing: no shelter there.
- Checks: sizes to 2021 from the new fetch equal the first ones within 1.3e-4; month labels of 2025-26 made by `elsewhere/`'s rule, equal on the three known months tried. `check.py`'s separate code covers the years to 2021 only; the reading itself was not rebuilt by someone else.

## Facts for the register: which of the 12 are true before costs (`facts.py`, to 2021 only; no mark)
Eight of 12 have a t over 2.5 before costs. "Left" = Sharpe before costs to the publication, then after it.

| Fact | Size and error (before costs) | Years, markets | Left after publication | Why | Where it stops | What it can serve |
|---|---|---|---|---|---|---|
| **The night pays, the day does not need to** (4) | Sharpe 0.95, t 5.1; 2.2 bps a dollar traded | 1993-2021, SPY QQQ; every stretch above 0 | all: 0.91 then 0.99 | guess: paid for news one cannot trade | 9 bps a side: -2.98 | when to hold an index held anyway: enter before the close, not after the open |
| **Stocks rise before the Fed speaks** (11) | 0.65, t 3.4; 13 bps a dollar | 1994-2021, SPY, 8 days a year; every stretch above 0 | two thirds: 0.73 then 0.47 | guess: the wait is paid | after costs 0.21 | a day to know, too rare to live on |
| **Stocks rise at the turn of the month** (3) | 0.58, t 3.1; 22 bps | 1993-2021, 10 stock funds | published in 1988: all these years are after | guess: pay and pension money | -0.18 in 2013-17; after costs 0.34, t 1.8 | the timing of a purchase |
| **Holding less when stocks swing** (6) | 0.57, t 3.1 | 1993-2021, 10 | **none: 0.71 then -0.13** (4 years) | guess | 2008-12, and from 2018 | nothing now |
| **A short fall in a rising index comes back** (1) | 0.57, t 3.0; 40 bps | 1993-2021, SPY QQQ | half: 0.73 then 0.41 (27 bps) | guess: hurried sellers | 0.01 in 2008-12; after costs 0.44, t 2.35 | nearest cousin of the bot's fall bets (link 0.01) |
| **A weak close is followed by a rise, a strong one by a fall** (2) | 0.56, t 3.0; 3.6 bps, filled at the next open | 1993-2021, 10; every stretch above 0 | three quarters: 0.59 then 0.45 | guess: last sellers go too far | dead by cost: -0.83 | an hour for an order already decided |
| **What rose over 12 months goes on** (5) | 0.55, t 2.9; 184 bps | 1994-2021, up to 26 markets | to 2021 all: 0.57 then 0.55; 2022-26: 0.24 | guess: slow investors | 2008-12 and 2022-24 | real perhaps, too small alone |
| **Stocks earn more in winter** (8) | 0.50, t 2.7; t 1.5 once holding is out | 1993-2021, 10; every stretch above 0 | all: 0.55 then 0.49 | guess; mostly the rise of stocks | not told apart from holding | nothing by itself |
| Last year's winners against losers (10) | 0.22, t 1.0 | 2001-2021, 21 | none: 0.41 then -0.19 | - | not seen here | - |
| Gold in autumn (7) | 0.03, t 0.1 | 2004-2021, GLD | **turned: 0.56 then -1.07 (t -3.0)** | looks like luck found by looking | since 2013 | a warning (D8's kind) |
| Carry on 3 currencies (12) | -0.28, t -1.1 | 2006-2021 | none | 3 currencies are too few | not seen here | - |
| The same month of past years (9) | -0.41, t -1.7 | 2005-2021, 21 | none: -0.44 then -0.39 | - | not seen here, short history (5 years asked) | - |

**The lesson:** patterns of these markets are often true, and worth 2 to 40 bps a dollar when they trade often; at 9 bps a side they are for whoever pays 1. Those that trade rarely survive the cost and are worth 0.2 to 0.5, which a bot at 1.77 cannot use.
**Not looked at:** the real cost of the bot's exchange on its index and metal perpetuals (9 bps is assumed; ideas 1, 3 and 11 hang on it); ideas inside the day; carry of raw materials; a smaller share than 1 part for 2.

# Variant 14, the book of what is true (reopened at the design session's request, 2026-12-24, 18:45 Paris; frozen and committed before any figure of it)
Question: one idea at a time is too weak; is a BOOK of all the true ones enough? The number asked of an unlinked book: Sharpe 0.86 alone, to add 0.2 to the bot.
- **Lines, no choice among them:** the 8 of 12 with t over 2.5 before costs to 2021. Six trade: 1 short fall, 3 turn of the month, 5 trend, 6 less when it swings, 8 winter, 11 before the Fed. Two only say WHEN an order already decided is sent:
  - **Night against day (4), on its own markets, SPY and QQQ:** the calendar lines (3, 8, 11) know their dates before; they buy at the close as before, and sell at the NEXT OPEN instead of the close: one night more. Orders that read the day's close cannot be sent before the next open; nothing changes for them.
  - **Weak or strong close (2), on its 10 stock funds, for orders due at an open:** if the day before closed strong (0.8 or more) a purchase waits one day; if it closed weak (0.2 or less) a sale waits one day. One day at most, then it is sent whatever the close.
- **Equal risk:** each line over its own usual swing (`size/mix.py`'s `swing`, of its gains alone after 9 bps, known the day before), over the number of lines that have one (3 at least); the scale is refreshed at month ends only, so as not to trade every day for nothing.
- **Orders netted:** at each moment (a close, an open) all lines' wants in a market make one order; the cost is on that order.
- **Costs:** (a) 9 bps everywhere. (b) for S&P 500, Nasdaq 100, gold, silver, copper, WTI, Brent, gas: 5 bps of fee + what the public book costs beyond the middle at 250 and at 2,500 USD (median of the samples, `costs.py`) + funding less the bill rate, paid by longs, received by shorts (median of
  the hourly rates to 2026-08-31, contracts with 30 days of history or more; the others get the middle of those); 9 bps on the funds not listed. Nasdaq: the cheaper of its two contracts. `PF_SPXUSD` is a coin of that name (0.27 USD), not the index: not used.
  **Funding can only cost** (added after the rates were seen and before any figure of the book): these contracts are 1 to 8 months old and their rates wild (a year, middle day: S&P 500 -6 %, silver +31 %, copper +100 %). Laid on 28 years, a rate that pays the holder would make a gain that is not the ideas'.
  The side that would receive gets nothing; the side that pays, pays. The version with both is shown beside, and the one without funding.
- **The mark: 0.86 to 2021 under (b) at 2,500 USD** (the harder of the two). Reached: one reading of 2022-01 to 2026-08, the trend's part apart. Not reached: closed for good, and the number of such ideas needed: N = 0.86^2 (1 - link) / (Sharpe^2 - 0.86^2 link), from their mean Sharpe and mean link.
- **Beside it, the honest twin:** the same book built each 1 January from the ideas, of all 12, whose t before costs was over 2.5 to the year before (at least a year of days); 2 and 4 then act as above, only in the years they are in. The frozen book was picked after seeing these years: its figure is flattered; the twin's is not.
- **Shown:** without the two timing rules; without netting; only on listed markets; by stretch; links between lines and with the bot; beside the bot by mix.py's rule; what is left once holding stocks is out.
- **Expected:** mean Sharpe of the six 0.42 after costs, mean link about 0.2: (a) 0.6 to 0.8, (b) 0.05 more at best, the twin 0.3 to 0.5; the timing rules worth under 0.05. The mark not met.
- **Provisional:** the books are sampled on Christmas Eve, stock markets closing at 18:00 UTC; medians are to be made again on ordinary days. Funding history: 8 months at most.
- Count: variant 14 (the twin and the other lines shown decide nothing).

Why this can't leak: sizes and scales as in `second_book.py`; the wait reads the close before the open it delays; the twin picks on years before; today's order books are a cost laid on all years, not a signal; no price after 2021-12-31 is read.

## Variant 14: result to 2021 (read once the 20 samples of 24 December, 18:46 to 20:36 Paris, were in; `book14.json`)
**0.57 under (b) at 2,500 USD; the mark was 0.86: NOT MET. Closed for good. Nothing of 2022 on was read.** No cost can change it: with no cost at all the frozen book gives 0.79. So the prices of ordinary days can move (b), not the verdict.

| Sharpe to 2021 | no cost | (a) 9 bps | (b) 250 USD | (b) 2,500 USD |
|---|---|---|---|---|
| Frozen book, from 1993-05 (error 0.19) | 0.79 | 0.54 | 0.57 | 0.57 |
| Same book, from 2004 only | 0.72 | 0.47 | 0.50 | 0.49 |
| **Honest twin** (ideas picked on the years before; from 2004, error 0.24) | 0.58 | 0.32 | 0.35 | 0.35 |

- Compare the twin with the second line, not the first: same years. Having picked after seeing flatters by about 0.15.
- By stretch, (b): 1993-2001 0.55, 2002-07 1.26, 2008-12 0.39, 2013-17 0.61, 2018-21 -0.03.
- **Beside the bot, 2018-11 to 2021: 2.62 without, 2.47 with.** Link with the bot 0.15. What is left once holding stocks is out: t 2.1 (twin 0.5).
- Under (b): the timing rules bring 0.00 (0.57 without); netting and timing together 0.00 (0.57 without); listed markets only 0.44; no funding 0.58. With funding also as a gain 0.78: not the ideas' (one silver, one S&P contract, 39 and 255 days of history laid on 28 years), and still under the mark.
- **Links between lines:** 0.04 to 0.46, mean 0.16; the highest: 6-8 (less when it swings, winter) 0.46, 3-6 0.31, 5-6 0.30, 3-8 0.29. Mean Sharpe of a line in the book, (b): 0.35.
- **How many such ideas for 0.86** (mean Sharpe s, mean link q, from the six lines under (b), 2,500 USD):
  if truly unlinked, 6 (6.1 of 0.35 each). At their real links it hangs on the years:

  | Years | s | q | Ideas needed | The most any number gives |
  |---|---|---|---|---|
  | From 1993, the frozen book | 0.35 | 0.16 | 462: on a knife's edge, read it as none | 0.86 |
  | From 1996, past the defect below | 0.40 | 0.18 | 21 | 0.95 |
  | From 2004 | 0.32 | 0.20 | none is enough | 0.72 |

  At best 21 ideas as good as these six, when 12 patterns gave six. More of the same family does not do it; less linked or stronger ones are what is missing.

### A defect of the frozen rule, seen after the reading (`start14.py`; decides nothing)
In spring 1994 the short-fall line had traded so little that its usual swing was tiny: its scale went to 21.8 (2.8 usually) and the book held 6.5 times its money. Its three worst days (-13, -10, -7 %, 29 March to 4 April 1994) weigh on 28 years: inside the book the line gives 0.06 instead of 0.44.

| Under (b), 2,500 USD | from 1993 | from 1996 | from 2004 |
|---|---|---|---|
| As frozen | 0.57 | 0.72 | 0.50 |
| Scale never over 8 | 0.68 | 0.72 | 0.50 |

The verdict holds in each of them. But "no cost can change it" is true of the frozen book only: from 1996 it gives 0.95 at no cost, 0.72 after. The ideas are true together; costs take about a quarter.

### The contracts, and what a side costs (medians of 20 samples, Christmas Eve; PROVISIONAL)
| Market | Contract | Beyond the middle, 250 / 2,500 USD | With the 5 of fee | Traded in 24 h to 18:45 Paris, 24 Dec, USD |
|---|---|---|---|---|
| **S&P 500** | **PF_SPYXUSD** | 2.0 / 2.0 | 7.0 / 7.0 | 278,677 |
| Nasdaq 100 | PF_US100USD (kept, cheaper) | 1.3 / 1.8 | 6.3 / 6.8 | 237,841 |
| Nasdaq 100 | PF_QQQXUSD | 2.3 / 2.9 | 7.3 / 7.9 | 296,601 |
| Gold | PF_XAUUSD | 0.8 / 0.9 | 5.8 / 5.9 | 3,547,731 |
| Silver | PF_XAGUSD | 1.7 / 1.8 | 6.7 / 6.8 | 1,576,717 |
| Copper | PF_XCUUSD | 9.7 / 19.1 | 14.7 / 24.1 | 5,158 |
| WTI | PF_WTIOILUSD | 2.5 / 2.8 | 7.5 / 7.8 | 881,175 |
| Brent | PF_BRENTOILUSD | 4.4 / 4.6 | 9.4 / 9.6 | 106,617 |
| Gas | PF_NATGASUSD | 9.1 / 10.0 | 14.1 / 15.0 | 85,670 |

`PF_SPXUSD` is a coin (0.27 USD), not the index. The volumes are a holiday's too. Seven samples fell before New York's early close (19:00 Paris), 13 after. The sampler was stopped by its own time limit, nothing lost.

Not measured again on an ordinary day: the study session dropped it (24 December), no price can change the verdict. The costs above stay Christmas Eve's: do not reuse them as ordinary ones.
