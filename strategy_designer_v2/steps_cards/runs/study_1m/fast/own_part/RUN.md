# Dig 22 `own_part`: trees taught on a coin's own part of its move (from 2026-12-25, 23:45 Paris)
Brief: `../BRIEFS.md`, "Dig 22". **State: design with the checker's points in it (00:15 Paris, 26 December), nothing taught, nothing read.** Sent to the main checker before any computation. (Premium, 3 signals, added at 23:58, forgotten in the first commit; nothing had been computed.)

# Written before any figure
## The question, in plain words
On a day, about 63 of 100 of a coin's move is common to all. The rest is its OWN part. Taught on what is known of 100 coins, do the trees say which coins will do better than their share of the common move over the next 1, 5 or 10 days, well enough to pay the cost?
**Never done** (read in the code): `learning/walk.py` always taught the whole move; `filter/` the gain of the bot's bets. **Near it:** the 4-hour model's sayings traded coin against coin, to 2021: Sharpe -5.44 after costs (`learning/doubt.py`); its link coin against coin in the hard years 0.010 at 4 hours (finding 90).

## Words
- **Day d** ends at 00:00 UTC. All that is read is known at that hour; the move starts at that close.
- **List of the time:** each month, Binance's dollar perpetuals ranked by dollars traded over the 90 days before; first traded 90 days before or more; traded the day before; places 1 to 100. Dead ones in. Out: stable coins, metals, stocks, funds, indexes, wrapped and leveraged tokens (`failed_rise/look.py` NOT, `cross_section_wide.py` OUT, `checker/not_coins.json`). ICP, CVX, QNT, MANA are never fetched, by name. Compared with the checker's own list (`checker/opposites_lists.csv.gz`), gaps said.
- **To teach before September 2020** (few perpetuals): the same rule on Binance's spot pairs, 2018-01 to 2020-08. Never forecast there.
- **Mended prices:** `later/exchanges.py` (exchanged tokens; LUNA, PUMP, LIT: the name given to another coin is cut in two; the days missing in early 2022 filled by `later/data.py holes`). It stops on an unknown case; a stop is looked at and said, never silenced.
- **Older days of a perpetual:** its price before its first day is carried back with the moves of the same coin on spot (the pair is accepted if both prices agree within 5 % on their common days); used for signals, b and s only, never for a target.
- **Common move** of a stretch: the average, equal parts, of the moves of the coins of the list on day d. **Share b** of a coin: the slope of its daily moves on the common one over the 120 days to d (60 needed), then 2/3 of it + 1/3 (the usual pull towards 1).
- **Own part over h days** = its move from d to d+h, less b x the common move from d to d+h. **A coin that stops:** after its last day with a trade in Binance's daily file, its move AND its common part are 0; the last price is that day's close; each case is printed (checker, 5). The same for a coin that only pauses at the end of a stretch: at the time one cannot tell (mended by proof (b), 00:50 Paris: with the later days known, a coin that came back was taught otherwise than the cut data allowed).
- **Usual own swing s:** spread of its daily own parts over the 90 days to d (45 needed).
- **Target:** own part / (s x square root of h), less the average of the list that day, cut at +-4. **h = 1, 5, 10: three variants.**

## The model: the trees of `learning`, not tuned
LightGBM, 200 trees, step 0.03, 15 leaves, at least 1,000 rows a leaf, half the signals and 70 % of the rows a tree, seed 1. One model a target (no separate "size": the target is already in usual swings; this is a difference with `walk.py`, forced by the target).
**Walk:** a new model each quarter, first 2021-01-01, last 2026-07-01 (23). Taught on every day before (every 2nd day at h = 10, `walk.py`'s h // 4 rule) whose outcome ends 2 days or more before the quarter.
**Signals enter as their rank among the coins of the list that day** (0 to 1; missing stays missing). On a day when under 80 of 100 coins of the list have a signal, it is set missing for all, so that a hole does not name a coin (checker, 8). **Three mends after a dry run of the signals that computed no forecast and no link (00:16 Paris):** a stretch of 180 or 365 days counts from the coin's first day if it is younger; a coin with no pair on Binance's spot counts as all perpetual; the common move of the spot list serves as the past of the perpetuals' list in September 2020. Still missing nearly everywhere by the 80 rule: growth of the coins out and share already out (never used, so 59 signals at work), worth in most of 2025 and 2026. Why ranks: the target compares coins of one day; a raw level would tell the trees the date or the market. This is the design's main choice; it is made once.

## What the model reads: 61 signals, all at the close of d
| Family | Signals | Delay |
|---|---|---|
| Past moves (15) | own part over 1, 3, 7, 14, 30, 90 days; whole move over 1, 7, 30, 90, 180, 365; the same less BTC's over 30; move of the 30 days before the last 7; largest daily rise of 30 days | none: closed days |
| Shape (8) | distance under the highest close of 20, 90, 365 days; above the lowest of 20, 90; share of rising days of 30; lean of the daily moves of 30 (skew); how straight the 30-day path is | none |
| Swing (7) | whole swing 7, 30, 90; own swing 30; 7 over 90; share b; the day's high over the close, mean of 7 | none |
| Volume (9) | dollars 30; 1 over 30; 7 over 90; place change against 90 days ago; dollars a trade over its 90-day usual; buyers' share 1, 7, 30; move a dollar traded (30) | none |
| Perpetual against spot (2) | perpetual's part of the dollars, 30 days; its change against 90 | none |
| Age and size (5) | days since first listed on Binance; worth (coins in circulation x price); dollars traded over worth; growth of the coins in circulation over 12 months; share of the largest number of coins already out | the first Sunday's page of each month (CoinMarketCap as published then), used from the day after, a name accepted only if its page price is within 20 % of ours; missing before 2020-12 |
| Funding (4) | paid the last day, 7, 30 days; 7 less 30 | prints of the day itself |
| Premium (3) | the perpetual's gap to its index at the close; mean of 7, of 30 days | the day's own candle |
| Open contracts (4) | dollars over worth; over dollars traded (30); change in coins over 1 and 7 days | last row stamped 23:50 or before; missing before about 2021-12 for most |
| Accounts (4) | long over short: large by size, all accounts, change of the first over 7 days; buyers' over sellers' volume | the same |

**Chain use: left out.** No file of ours holds it for these coins. **Not read:** anything of the bot, of other venues, any text. **No signal will be added or dropped after this.** The signals were chosen knowing 2022-26: findings F3 and later/ (the coins that swing least did better, 16 quarters of 19), 7, 9, 29, A41, funding (carry/). So a link found here is flattered, and 2022-26 is read once.

## What is read
1. **Link of ranks, a day:** among the coins of the day, the rank correlation of the forecast with the target uncut. Averages by year; 2022, 2025, 2026 apart and together; 2022-26 together; 2021 shown.
2. **Link of money, ONE figure over all days of a span** (checker, 1): sum of f x y over root of (sum of f squared x sum of y squared); f = the forecast centred that day, y = own part / (s x root h), uncut, centred that day. A daily average of correlations would shrink the days when a sold coin jumps. **Why two links:** the middle coin loses to a few that double; a rank link can be positive while the money is not. Every line below asks for BOTH.
3. **Errors:** blocks of 20 days AND of 60 days, drawn again 2,000 times; **the wider counts** (checker). Beside: the same forecasts against targets where whole coins are exchanged at random, one exchange a quarter, 500 draws, with their middle, which need not be 0.
3b. **The paper book** (checker, 2): h books side by side, one made each close, position f / s sized to 1 account held, earning the coins' own parts day by day (that is: covered by the average coin). Its Sharpe before cost, and after its own costs (each coin's cost weighted by what is traded; and at 1.5 times).
3c. **Apart:** the links on days when the common move of the outcome rose, and fell.
4. **Late:** the move from d+1 close; and from ONE HOUR after d's close (Binance's hourly candles) to the same end: the last price of a thin coin bounces back.
5. **Taught on nothing:** targets shuffled among the coins of the same day, the same chain, 3 seeds, h = 1, 5, 10: the link must be within 2 errors of 0, but for one in the 18 (luck gives about one). If not, the chain leaks and nothing else is read. **And taught on whole coins exchanged,** one exchange a quarter, 3 seeds: shown (persistence kept, so coins can be learned by heart; checker, 7).
6. **Which signals carry it:** weight in the trees by family, by year; and the link left when one family is hidden at reading (set to missing). Described, not used to choose.
7. **The two sides apart:** the 20 coins best said and the 20 worst: own part in bps a day held, by year.
8. **The two factors:** dollars traded a day by an account of 1, and gain a dollar, before and after cost.

**A leak found by proof (b) and mended before any teaching counted (00:45 Paris):** the signal "place change against 90 days ago" ranked a coin among those that are in a list at any date, later dates included: 12,782 rows wrong to June 2023, by 0.125 at most. Now ranked among all pairs that trade that day. The made-up coins of `test.py` could not show it: there every coin is in a list.

## The link needed (finding 90's method, common move out)
Position = forecast centred that day / s, sized to 1 account held. **Needed to pay** = cost of a dollar x dollars turned over a period / (own swing over h of one account so held). A fresh forecast turns 1.128 accounts a period; the forecast's own turnover is measured and used, both shown. **Needed for a Sharpe of 1** = needed to pay + 1 / root of (K x 365 / h), K = separate bets of a stretch of h days, common move out: `breadth/count.py`'s estimator on this list's own parts over h days end to end, by year (checker, 2: not the daily K; `breadth/` had 72, 73, 58, 51, 60 a day for 2022 to 2026).
Cost a side: ours by coin and year (`spread/by_coin.csv`); for coins never measured 26 bps in 2021-23, 18 from 2024 (`failed_rise/low.py`).
**THE LINK PASSES, for one h, if** over 2022-26 both links reach the line of Sharpe 1 at the forecast's own turnover, AND over 2022, 2025, 2026 together both reach the line to pay, AND both are over 2.4 errors from 0 (three variants), AND one day late keeps half or more (at h = 1, one hour late too), AND **the paper book reaches a Sharpe of 1 after its own costs over 2022-26 and is above 0 after them in 2022, 2025 and 2026 together** (checker, 2: a forecast that leans on groups moving together makes less than its link says). Shown, not asked: the same at 1.5 times the cost. **If no h passes: no money is computed. The dig is closed, and with it coins against coins.**

## Money, only for the h that passes (**if two pass: 5 days first, then 10, then 1**; fixed now, checker 4)
- Each close: buy the 20 coins best said, sell the 20 worst, 1 % of the account each. A coin leaves when it is out of the best (worst) 40; places are filled only as they come free. A position is brought back to 1 % when it is over 1.25 % or under 0.75 %. Nothing else trades.
- **Two covers, both shown** (checker, 3): BTC's perpetual, which can be held; and the average coin of the list, which is the own part itself. If the gain is there with BTC only, it is not the own part: it is bitcoin against the others (dig 19). The link of each with dig 19's opposite is shown.
- What is left of the common move (sum of share x size) is covered with BTC's perpetual, moved only when it is off by 2 % of the account.
- Gain from the next close to the one after for a decision at d (the trade is made one hour after 00:00: hourly closes of the coins held; if missing, the close of d). Own costs as above, both legs and the cover; funding paid and received.
- **Squeezes:** each sold coin is read at the day's highest price: the worst moment of the account; UNFI (June 2022: 11.3 times in a day at the exchange's mark) and RAVE (April 2026: 5.76 times the share sold, set again each day) shown whether held or not. Funding on the sold side by name.
- **Marks (the brief's):** Sharpe 0.86 or more after costs over 2022-26; above 0 in 2022, 2025, 2026 together; link with the bot's days under 0.2.

## Proofs asked of the code before the reading
(a) Made-up coins with a planted own-part link of 0.05: found within its error; with none: 0. (b) Everything made again from data that end 2021-06-30, 2023-06-30 and 2025-06-30 (checker, 6: accounts and open contracts are missing at the first): the same signals and forecasts to that day, difference 0. (c) My list against the checker's. (d) The renamed and exchanged coins printed by name, day by day, around their date. (e) A coin's b and s at d unchanged when the days after d are changed. (f) Rows by quarter, and share of missing by signal and year.

## Expected
| | 1 day | 5 days | 10 days |
|---|---|---|---|
| Rank link, 2022-26 (hard three) | 0.025 (0.02) | 0.035 (0.025) | 0.04 (0.03) |
| Money link | 0.012 (0.005) | 0.02 (0.01) | 0.02 (0.01) |
| Needed for Sharpe 1, own turnover | 0.03 | 0.03 | 0.03 |

Carried by swing, past moves and size; funding a little. The worst-said side carries it. The rank link passes in some place, **the money link does not: a miss, nine chances in ten.** Design session: 0.02 to 0.03 at 5 days, one in six. Study session: 0.02, 0.03, 0.03, one in ten.

## Variants and limits
- **Whatever comes:** the signals were chosen knowing 2022-26, so a pass is a candidate for days not yet read, not a proof.
- A target cut at 4 teaches nothing of squeezes, and ranks lose how large a signal is that day: chosen, and caught by the uncut reading.
3 variants (h). The shuffles, the late reading and the hidden families choose nothing. No second design whatever comes: no other list, share, scale, signal or setting is tried.
- Binance's prices; the bot trades Kraken, which lists fewer of these coins. If a link passes, the count of listed ones is the first question.
- Costs of most of the 100 coins are assumed, not measured.
- Signals that start in 2021-12 are missing in the first teachings: the trees learn them late.
- CoinMarketCap's pages may count circulating coins otherwise than the project; as published at the time.

**Why this can't leak:** the list, b, s, the ranks and every signal use closes to d (positions to 23:50, supply from the day after its page); targets start at d's close; a model is taught only on outcomes ended 2 days before its quarter; nothing after 2026-08-31 is asked for: outcomes that would end later are left out.

## The checker's points (2026-12-25 23:53 Paris; `checker/CHECKS.md` part 42), all taken
1 money link over all days; 2 the paper book and K on h days; 3 two covers; 4 order 5, 10, 1; 5 coins that stop; 6 three cuts; 7 whole coins exchanged; 8 the 80 of 100 rule; wider error of 20 and 60 days; days of rise and fall apart; one hour late; costs by what is traded and at 1.5 times. If a link passes, the checker gets the commit and the definitions only, and rebuilds blind.
**Known from the made-up coins** (`test.py`; the real size, 100 coins, 2018 to 2026): a planted link of 0.05 is found as 0.050 (0.002), 0.025 as 0.019 (0.003).
