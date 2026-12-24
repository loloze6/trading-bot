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

**Next:** the one reading of 2022-01 to 2026-08 for ideas 5 and 8, marks unchanged, is asked of the study session. Already known of these years: the near cousin of idea 5 on the 8 listed markets gave -0.05 (finding 21), and stocks rose.
