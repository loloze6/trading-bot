# Dig 19: the bot and its opposite held together (from 2026-12-25, 16:40 Paris)
Brief: `../BRIEFS.md`, "Dig 19". Before it: `../later/held/` (bitcoin held, the others sold: good in each year from 2022, account lost to one coin on smaller lists, lost in 2021). Parts 1 to 3 are observation; part 4 is one rule, its marks committed and sent to the checker before any number.

# Part 1. The one coin: can the ruin be avoided?
## Rules, written before anything is read (16:38 Paris)
- **Two ways to sell one coin for a share s of the account.** AS IT WAS: s sold at the month's start, the quantity held to the month's end. EACH DAY: the short is brought back to s of the account at each day's close.
- **Lists,** made at each month's start from the 90 days before (listed 90 days, dead ones in, the four final coins never, stocks and metals out by the longer list of 178 names): places 1 to 60, 1 to 100, 1 to 200, 101 to 160, on Binance's perpetuals from 2020 when there are 15 coins at least; the 60 most traded on spot, 2018 to 2021 (paper: many could not be sold). s = 1 / number of coins in the list that month.
- **The worst:** the 20 worst coin-months as it was AND the 20 worst each day, all lists together (the second has worst cases of its own); for all of them, Binance's HOURS: the reset done one hour late (at the price one hour after the close), and the worst hour inside the day, for both ways.
- **What the single worst coin takes:** in a day, in a month, over any stretch of months it stays in the list; at 60, 100, 200 coins; in points of the account, against the 3 points of part 4.
- **What the daily way costs,** points a year, over all coin-months: its fees (by coin, `../spread/by_coin.csv` where measured, the scale by place elsewhere, dearer in 2022 and 2023), and its gain less that of the monthly way, by what the coin did in the month, and among the falling ones by how steady the fall was (move from end to end over the sum of the daily moves, thirds). Funding is part 3's.
## What arithmetic says before any figure
Let r be the day's move. The daily way earns minus the SUM of r; the monthly way minus the PRODUCT less 1. So:
- in a steady RISE the daily way loses less (a coin x 42: the sum of small steps is far under 41);
- in a steady FALL it earns MORE, not less: it sells again after each step down (a coin halved in small steps: 0.69 s against 0.50 s). The brief and the message to me expect a cost there: I expect the opposite;
- it pays in BACK-AND-FORTH: a coin that ends where it began costs it about half the sum of the squared daily moves. With daily moves of 6 %, that is about 5 % of s a month, about 65 points a year for shorts of 1 in all. If prices had no memory both ways would earn the same on average: what one gains in trends the other gains in swings.
## Expected (guesses)
1. RAVE, one in 60: from 41 points to 8 (6 to 12) at closes; one hour late about the same; the worst hour of its worst day alone takes 2 to 4 points.
2. The worst coin-month of all lists each day: 10 to 12 points at one in 60, 3 to 4 at one in 200. **So 3 points are not kept at 60 coins, and only about at 200.**
3. The ruin (one coin taking the account) is gone at 60 coins and more. What is not gone: many coins rising together (2021), which this part does not look at.
4. Fees of resetting: 6 to 10 points a year at 60 coins, twice that on places 101 to 160.
5. Gain, the daily way less the monthly way: under it on the most traded 60 by 0 to 20 points a year in 2022-26, above it in the months that double; in steady falls above it by about a third.
**Why this can't leak:** lists and s from the days before each month; every reset at a price after the close it reads; nothing after 2026-08-31.

**Added 16:40 Paris, after a first look at the month ends and at the hours of 29 coin-months:** ranking by where a month ENDS misses what ruins: RAVE ended April 2026 at 2.7 times its start but stood near 100 times inside the month; UNFI rose more than 12 times inside one day. So the highest price of EACH DAY is read for every coin-month of the perpetual lists (Binance's daily bars), and three things are added: the worst close inside the month for the monthly way, the worst moment inside a day for both ways, and the error of the difference between the two ways (months drawn again). No rule, list or share changes.

## Part 1, read (16:44 Paris): the ruin goes, the limit of 3 points does not hold
**1. One coin, one part in 60 of the account, points lost** (month's end; worst close; worst moment inside a day)

| | As it was (quantity held the month) | Each day (back to 1/60 at each close) | Each day, and cut back at any hour it has grown by a quarter: worst moment |
|---|---|---|---|
| RAVE, April 2026 | 2.9; **138**; 179 | 9.6 at closes, 11.3 one hour late; worst moment **12 to 14** | 10 |
| UNFI, June 2022 | 1.0; 8.5; 22 | 6.2; worst moment **20 to 21** (x 12.9 in one day) | 12 |
| HIFI, September 2025 | 0.2; 7.4; 15 | 5.9; worst moment **17** (x 11 in one day) | 5 |
| DOGE, January 2021 | 11.5; 14.7; 30 | 8.1; 10 | 6.5 |
| LAB, May 2026 | 20.7; 20.7; 21 | 5.8; 5.9 | 5.8 |
| SIREN, March 2026 | 1.6; 12; 26 | 5.4; 9.5 | 6 |

RAVE ended its month at 2.7 times its start: a table of month ends does not show it. `later/held` said 41 points: I read it as counted to 14 April, the day its account was lost; the price went on rising after.
**One price is not counted:** BABY, 5 June 2026, x 101 for one minute ($3.7 million traded): the exchange's own mark, which closes positions by force, went to x 1.84. UNFI and HIFI are real: marks x 12.3 and x 10.4, 219 and 348 minutes wholly over 3 times, 2.5 and 1.1 thousand million dollars traded there (`moment.csv`).

**2. The most one coin takes, each day way, 2022 to 2026-08, against 3 points**

| Coins sold, equal parts | In a month, at closes | At the worst moment (BABY out) | Coin-months over 3 points at the worst moment | Same, as it was |
|---|---|---|---|---|
| 60 most traded | SIREN 5.0 | 6.3 | 11 of 3,304 | 35 |
| 100 most traded | SIREN 3.3 | 5.8 | 5 of 5,527 | 21 |
| 200 most traded (122 to 199 coins) | UNFI 2.9 | 9.4 (122 coins then); 5.1 with 199 | 4 of 9,686 | 15 |
| places 101 to 160 | RAVE 9.6 | 17 to 20 | 32 of 2,730 | 64 |

- **Not even 200 coins keep to 3 points.** With the daily way the worst coin takes 12 times its share at the worst moment (20.1 for 1.67): 3 points need a share of about 1 in 400. With the cut inside the day, 7 times (12 for 1.67): about 1 in 240.
- **A second way to lose, slower:** a coin that rises month after month. Over any stretch in the list: PEPE 8.0, INJ 7.1, SOL 7.0 points at 60 coins (2022-26); BNB 19.5 to 2021. "No single coin over 3 % of the account" must say over which time.
**3. What the daily way costs** (sold side alone, points a year for shorts of 1 in all; error by months drawn again)

| 2022 to 2026-08 | As it was | Each day | Difference | Fees | Difference with fees |
|---|---|---|---|---|---|
| 60 most traded | 28 (35) | 24 (33) | -5 (6) | 2.3 | -7 (6) |
| 100 | 31 (35) | 23 (33) | -8 (5) | 3.1 | -11 (5) |
| 200 | 30 (36) | 20 (33) | -10 (6) | 3.6 | -13 (6) |
| 101 to 160 | -6 (38) | -15 (34) | -9 (8) | 4.1 | -13 (8) |
| **60, 2020 to 2021** | -251 (98) | -216 (77) | +34 (24) | 3.8 | +30 (24) |

By what the coin did in the month (60 most traded, 2022-26; as it was / each day): fell over 50 % 11 / 15; fell 20 to 50 % 99 / 100; fell under 20 % 43 / 31; rose under 50 % -61 / -71; rose 50 to 100 % -34 / -30; at least doubled -29 / -21.
- **A steady fall is not where it costs: it earns more there** (steadiest third of the falls over 20 %: 54 for 44 points a year), because it sells again after each step down. It costs in the jagged falls (25 for 30), and most in **the months where the coin ends not far from its start** (falls under 20 % and rises under 50 % together: -41 for -19, so 22 points a year). The brief and the message expected the opposite sign in steady falls.
- So it is a trade: what it gives in quiet and jagged months (22 points a year) comes back only in part from the doublers (8), the rises of 50 to 100 % (4) and the big falls (5).
**4. 2021 is not cured.** Each day, the 60 sold still lose 265 points a year in 2021 (315 as it was) and 78 in 2023: many coins rising together, not one. Part 2 decides.

**Expected against found:** RAVE 8 (6 to 12): 9.6, right; the worst day alone 2 to 4: 4.3, a little low. Worst coin each day 10 to 12 at 60: right at closes (9.6), **wrong at the worst moment (20)**. 3 to 4 at 200: right at closes, 5 to 9 inside the day. Fees 6 to 10: **wrong, 2 to 4.** Gain given up on the 60, 0 to 20: 5. Steady falls earn a third more: a quarter more.
**Limits:** funding is part 3; before 2022 only 19 months of perpetuals with few coins; nothing says a short of these coins could be opened at size, nor that an exchange would not close it by force: the account must hold money for the worst moment. The hourly cut was tried on the 20 worst coin-months only: what it costs elsewhere is not measured.
**Checked:** daily closes of Binance's bars against the tables, gap 0; the daily way made again from them, gap 0; tests on made-up prices.
Files: `one_coin.py`, `highs.py`, `moment.py`, `within.py`; `tables/one_coin.json`, `highs.json`, `worst.csv`, `highs_worst.csv`, `moment.csv`, `within.csv`.

# Part 2. The bad years: the bot and its opposite together
## Rules, written before any figure of the pair (16:46 Paris)
- **The bot:** the replay of finding 82 (chosen without hindsight, 25 coins, spot, whole records), 2018-09 to 2026-08, at our own costs, from the size session (`pull/tables/bot_days.csv.gz`); v8 beside it (information: chosen knowing these years). Its missing first day of each four-month window is put back as 0. Funding is not in the bot's days: said.
- **The opposite:** bitcoin held for 1, the other coins of the list sold for 1 in all, equal parts, **set again each day** at the close. The 60 most traded: on spot to the end of 2021 (paper: bitcoin pays 0.0237 % a day, the sold coins give nothing, many could not be sold), on perpetuals from 2022 with Binance's own funding. Costs: the coin's measured one, the scale by place elsewhere, on every daily correction. Beside it: the same held by the month; places 1 to 200 and 101 to 160 (from 2022).
- **Size, known at the date:** each leg divided by its own swing over the 90 days before (60 at least), up to the day before. **The pair, plain: a quarter of the risk to the opposite,** three quarters to the bot, as `later/held` had it; a half beside it.
- **Read:** Sharpe with error, each year, 2018-21, 2022-26, all; the pair less the bot (30-day blocks drawn again, both together); worst fall at equal swing; every month of 2018 to 2021 for the bot, the opposite and the pair; the 20 worst days of the PAIR, with what each leg, bitcoin and the average sold coin did.
- Observation: nothing here passes or fails. The marks are part 4's.
**Expected (guesses):** the pair less the bot, a quarter: about +0.3 of Sharpe in 2022-26 (the years where the opposite was found), -0.2 in 2018-21, near +0.1 over all. 2021 alone: the opposite loses heavily from January to April, the bot gains, the pair still earns, at about half of the bot's Sharpe. Setting it each day instead of each month changes the pair by less than 0.1. The worst days of the pair are days when small coins jump while bitcoin stands, and the days after the bot turned long.
**What it cannot say:** 2022-26 was seen (8 versions in `later/held`, and part 1); 2018-21 is paper for the sold side.
**Why this can't leak:** list from the 90 days before each month, sizes from the days before each day, the replay's strategies chosen on the windows before; nothing after 2026-08-31.

## Part 2, read (16:47 Paris): the opposite helps since 2022, takes away in 2021, and over all the gain is not shown
**Sharpe (error by 30-day blocks), our costs, the 60 most traded sold and set again each day, a quarter of the risk:**

| | All (2018-11 to 2026-08) | 2018-21 | 2022-26 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bot (replay) | 1.83 (0.38) | 2.54 | 1.31 (0.53) | 1.86 | 2.36 | 3.23 | 2.21 | 1.37 | 0.34 | 3.04 | 0.65 | 0.72 |
| Opposite | 0.26 (0.35) | -0.55 | 0.81 (0.43) | -0.86 | 0.98 | -0.35 | **-2.26** | 1.07 | 0.48 | 1.01 | 0.85 | 0.50 |
| Pair | 1.97 (0.38) | 2.44 | 1.63 (0.53) | 1.72 | 2.64 | 3.23 | 1.58 | 1.68 | 0.52 | 3.66 | 1.05 | 0.84 |
| **Pair less bot** | **+0.14 (0.10)** | **-0.10 (0.21)** | **+0.31 (0.13)** | -0.14 | +0.28 | 0.00 | **-0.63 (0.38)** | +0.31 | +0.18 | +0.62 | +0.39 | +0.12 |

Worst fall, bot then pair, everything brought to 10 % a year of swing: 17.5 and 15.9 % over all, 7.6 and 7.9 to 2021, 18.0 and 16.4 since.

| Pair less bot | All | 2018-21 | 2022-26 |
|---|---|---|---|
| 60 most traded, half of the risk | -0.04 (0.29) | -0.76 (0.55) | +0.48 (0.36) |
| 60 most traded, held by the month, a quarter | +0.16 (0.10) | -0.12 (0.20) | +0.35 (0.13) |
| places 1 to 200, each day, a quarter | - | - | +0.19 (0.14) |
| places 101 to 160, each day, a quarter | - | - | **+0.09 (0.14)** |
| v8 in place of the replay (information) | +0.15 (0.10) | -0.09 (0.18) | +0.30 (0.12) |

- **Under the 0.2 that part 4 asks over 2018-26,** and under it on both other lists since 2022. The gain is on the list and in the years where the opposite was found.
- **2021 costs what one good year brings:** from January to April the average coin beat bitcoin by 50, 25, 24 and 36 points a month; the opposite lost each month, the pair kept 2.3 of the bot's 8.9 points in those four. It stayed above 0 in 2021 at a quarter (1.58), not at a half (-0.04).
- **The 20 worst days of the pair are the bot's own worst days:** market falls (bitcoin down on 15 of the 20). The opposite gains on 14 of them, but at a quarter it returns little (8 November 2022: -2.9 becomes -1.7). On the other 6 the opposite loses too; on 5 of them the small coins rise more than bitcoin.
- **2023 is where the bot fell most** (19.5 % at that swing); the opposite takes 2 points off it.
- Setting it each day in place of each month costs the pair 0.02 to 0.04: small beside what it saves (part 1).
**Expected against found:** 2022-26 +0.3: +0.31. 2018-21 -0.2: -0.10. Over all +0.1: +0.14. 2021 "about half of the bot's Sharpe": 1.58 for 2.21, better than guessed. Each day or each month under 0.1: right. **Worst days "when small coins jump": wrong, 6 of 20 only.**
**What the +0.31 is worth:** two errors, but read on the years and the list where the opposite was found; not a proof.
**Checked:** the day-by-day book's moves against part 1's sold side plus bitcoin's own days, month by month, 96 months: gap 0; tests on made-up prices. No other remake yet.
**Limits:** funding is in the opposite, not in the bot (it holds 2 % of the account net long on average at size 1, so little); to 2021 the sold side is paper.
Files: `pair.py`; `tables/pair.json`, `months.csv` (every month of the three), `pair_days.csv.gz` (the opposite books' net days).

# Part 3. What it costs to hold the opposite, and what could be sold
## Rules, written before (16:52 Paris)
- **Funding, Binance's own, 2022 to 2026-08:** the sold side and bitcoin apart, points a year for 1 of each, by year; the worst weeks (7 days) of the sold side; how much of it comes from the ten coins that charged most; and in the weeks when the sold coins fell or rose most.
- **Kraken's own funding** exists for the last year only: the same coins and days on both places, 2026-01 to 2026-08 (nothing after 31 August is read).
- **Which coins could be sold on Kraken:** its list of contracts today with their opening dates (contracts it has removed are not in it: a count too low in the past). By year: how many of the 60, 100, 200 and of places 101 to 160 had one on the day. Then the opposite made ONLY of those, and the pair with the bot, as in part 2 (at least 15 coins).
- **What a small order costs there now:** the order book of each sold coin of August 2026 that Kraken lists, by name, three pictures five minutes apart: half the spread and depth for 250 dollars, plus the fee of 5 bps; against the scale used (9.5, 15, 25). A price of today is used for a cost, for no gain.
- **Coins removed from the exchange while sold:** how many, at what price the short ends (against the start of the month, and 7 and 30 days before), what they paid in funding in the last 7 days, and what they brought or cost in all.
**Expected (guesses):** the sold side PAYS funding, about 5 points a year, more in 2025-26 (part 2 shows 14.6 and 14.3 for the two sides together), bitcoin about as much; the worst week about 1 to 2 points; half of the sold side's bill from ten coins being squeezed. Kraken's funding is milder. Kraken lists a third of the 60 in 2022, three quarters in 2026, half of places 101 to 160 at best. On Kraken's coins only, the pair's gain falls from +0.31 to about +0.15 since 2022. Orders cost 10 to 15 bps on the sold coins, near the scale. Removed coins fall before they go: the short gains on them.
**Why this can't leak:** costs and dates of listing; funding of each day on that day; the list of a month from the days before it.

## Part 3, read (17:10 Paris): holding it is affordable; one of the two lists cannot be sold on Kraken
**Funding, 60 most traded, points a year for 1 sold and 1 of bitcoin held (Binance's own):**

| | 2022 | 2023 | 2024 | 2025 | 2026 | All |
|---|---|---|---|---|---|---|
| Sold side received | -5.6 | +3.2 | +12.8 | -9.5 | -11.7 | -1.5 |
| Bitcoin paid | 4.2 | 7.9 | 11.9 | 5.1 | 2.6 | 6.6 |

- **The sold side pays in the bad years and receives in the good ones.** Worst weeks about 1 point (December 2025, November 2025), 1.1 to 1.3 on places 101 to 160. Places 101 to 160 pay 20 points a year in 2026.
- On the 60, ten coins pay 3.0 points a year and all the others receive 1.5: the bill is a few squeezed coins (LAB, PIPPIN, AXS, SOON).
- Funding is worst in the weeks when the sold coins fall (-4) and best when they rise most (+4): it takes back a little on both sides.
- Kraken's own funding, January to August 2026, the same 10,315 coin-days: a short receives -6.0 % a year there, -5.1 on Binance. About the same.
**What Kraken lists, of 100 coins of the list on the day** (today's contracts by their opening date: survivors only):

| | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| 60 most traded | 30 | 56 | 74 | 83 | 72 |
| places 1 to 200 | 18 | 33 | 38 | 51 | 47 |
| **places 101 to 160** | 6 | 14 | 20 | 35 | **36** |

- **Places 101 to 160 cannot be sold there:** 15 coins at once only from late 2024, 20 to 23 since. RAVE, UNFI and HIFI have no contract there (the checker).
- **The 60 most traded, on Kraken's coins only** (30 coins in 2022, 41 to 50 since 2024), the plain pair less the bot from September 2022: **+0.25 (0.13)**, against +0.34 (0.13) on all coins the same days. The opposite alone falls from 0.80 to 0.45. In 2026: 0.00. So Kraken's list takes a quarter of the pair's gain; it does not kill it.
**What a small order costs there today** (250 dollars, three pictures, 25 December, a quiet day): the 39 coins of the 60 that Kraken lists 8.0 bps in the middle, 9.1 on average, fee in, for 11.3 asked by the scale; the 17 of places 101 to 160 13.1 for 22.1. **The scale is dear enough;** DEXE is the exception (34).
**Coins removed while sold:** 12 of 3,304 coin-months on the 60, 61 of 9,686 on the 200. In the middle they ended their last month 6 % and 19 % lower. In all they brought the seller 1.3 points in 5 years on the 60, 8.2 on the 200, 13.4 on places 101 to 160: small on the 60, not on the last list. Worst: BNX +66 % in its last month.
**Expected against found:** sold side pays 5 a year: 1.5 over all, right only for the bad years. Worst week 1 to 2: 1.1. Half of the bill from ten coins: more than the whole of it. Kraken a third in 2022 and three quarters in 2026: right (30, 72); half of places 101 to 160: wrong, 36. Pair on Kraken +0.15: better, +0.25. Orders 10 to 15 bps: less, 9.
**Mended on the way:** the first pictures read Kraken's books from the wrong end (the lowest bids first): thrown away and taken again.

## Correction to part 1: what one coin takes IN THE PAIR
Part 1 counted the account selling 1 in all. In the pair the opposite has a quarter of the risk and small coins swing a lot, so **the sold side is only 4 to 15 % of the account** (8 % on average) with the pair at a 20 % worst fall. One coin in 60 is then 0.1 to 0.25 % of the account, and 12 times that (UNFI's worst moment) is 0.8 to 3 %. **So "3 points need 1 coin in 400" holds for the opposite alone, not for the pair,** where 60 coins are about enough.
**What the plain pair gives away, at 10 % a year of swing, points a year:** 2018-21 24.4 for the bot's 25.4 (-1.0); 2022-26 16.3 for 13.1 (+3.2); all 19.7 for 18.3 (+1.4).

# Part 4. The one rule: the opposite stands aside while small coins are in season (variant 2; the plain pair of part 2 is variant 1, read and missed)
## The rule, written and sent to the checker before any number (17:11 Paris)
**Reason.** The seller of small coins loses when they beat bitcoin for months on end (January to April 2021), and such stretches last because they feed on themselves: gains bring buyers. The bot lives on those stretches, so nothing is lost there by leaving it alone.
1. **The lead of the small coins, L:** over the last **90 days**, the sum of (the average sold coin's move less bitcoin's move), each day of the list held that month, up to today's close. The average is taken as if every coin of the list were set again each day.
2. **Tomorrow the opposite is held if L is at or under 0; it is out, both sides, if L is above 0.** No other threshold, no waiting time. Going in or out pays the full cost of both sides.
3. **All the rest is variant 1's:** bitcoin held for 1, the list sold for 1 in equal parts, set again each day; each leg sized by its own swing of the 90 days before (the opposite's swing measured as if always held); a quarter of the risk to it; the bot's three quarters never move.
**Why 90 days:** it is the one length of this dig (it makes the list and the sizes), so no new number enters. **I have not chosen it blind:** I have read part 2's months of 2018 to 2021. By hand from that table, 90 days would be out from about the end of January 2021, 28 days from about mid-January; I keep 90, the later one. Beside, not deciding, counted: 28 days (the length of the study's coin-against-coin book) and 180.
## What is read, once
- **Lists:** A the 60 most traded (spot to 2021, perpetuals from 2022); B places 101 to 160 (spot from the first month with 15 such coins, to 2021; then perpetuals); C the coins of A that Kraken lists that day, from 2022 (survivors only, information on what could be had: not a third proof).
- **The marks, as given:** the pair less the bot at least +0.2 of Sharpe (a) over all its days to 2026-08 and (b) in 2022-26, on A and on B, C shown; (c) the pair's worst fall not deeper than the bot's at equal swing, on A and B; (d) no coin takes over 3 % of the account: the pair brought to a 20 % worst fall, each coin's losses and the funding it charged summed over an episode (from its lowest sum to the worst moment after), the last day at its high on the exchange's MARK, perpetuals. It passes only if all hold.
- **The seasons, one by one, on A and B:** a season runs from a low to a high of the running sum of (average coin less bitcoin) that rose by 30 points or more before giving 30 back. For each: dates, size, the points the opposite would have lost, the part avoided by standing aside, the day it stepped out. And the price: what the opposite earned on the days it stood aside outside the seasons.
- **Beside, not deciding:** by year; 2018 and 2019 apart (paper, few coins); the corrections filled one hour after the close (2022 to 2026, A); the result without the months in which a sold coin was removed; the days in and out, the cost of the moves.
## Expected (guesses)
Out about a third of the days. 2021: from -0.63 to about -0.25, since it steps out late, after January. 2022-26 on A: from +0.31 to about +0.22, because it is out after each rebound, when coins then fall. All: +0.14 to about +0.17: under the mark. On B in 2022-26: from +0.09 to about +0.12. It catches half of the points of the seasons that last over two months and nothing of the short ones. The 3 % holds on A and nearly on B. **One chance in ten to pass everything.**
**What a pass would prove:** little. 2022-26 was seen many times; 2018-21 was seen by month in part 2; one season like 2021 exists. An error of 0.10 to 0.13 on the difference makes +0.2 less than two errors. A pass would be a candidate for days nobody has read.
**Why this can't leak:** L, the list and the sizes use closes up to the evening before; nothing after 2026-08-31.

## Added before the run, from the checker's answer (its part 37; 17:16 Paris; no number of the rule computed yet)
1. No opposite, and no day counted for the pair nor for the bot, until L has its 90 days. Across January to March 2022, L uses the days of the list as it was then.
2. The 3 % uses the share of THAT day: the sold side that day over the coins that day, never 1/60 (places 101 to 160 hold 23 coins in January 2022, 60 only from July 2023). The worst moment is counted whether the rule was in or out, and it is said which.
**Shown beside, the marks unchanged:** (3) the rule less the PLAIN PAIR with its error, beside the pair less the bot; "all" on A without 2021. (4) The in-and-out calendar moved by a random number of days (wrapped, at least 90 away, 1,000 times, costs in): how many of 100 do as well. (5) Everything filled one DAY late, A and B, all years. Also 90-day blocks beside the 30-day ones; the bitcoin leg and the sold leg apart; if 28 or 180 days change the sign of rule less plain pair, it is said in the first line; 28 days counts as looked at.
**A pass on A with a miss on B is a miss.** On B the verdict says two things apart: whether the FACT holds there, and that it could not be HAD there (Kraken).
**Mended in part 3's code, before this run:** on Kraken's coins each month was charged as a full entry; now only what changes is paid.

## Part 4, read (17:25 Paris, 2026-12-25): THE RULE MISSES, on A and on B
| Marks | A, the 60 most traded | B, places 101 to 160 | Met |
|---|---|---|---|
| Pair less bot, all days, +0.2 asked | **+0.08 (0.08)** | **-0.07 (0.09)** | no, no |
| Pair less bot, 2022-26, +0.2 asked | **+0.14 (0.12)** | **-0.05 (0.11)** | no, no |
| Worst fall at equal swing, bot then pair, % | 17.9, 16.1 | 18.1, 18.0 | yes, yes |
| Most one coin takes, % of the account, 3 at most | 1.1 (SIREN) | 1.9 (UNFI, one of 29 that month) | yes, yes |

A from 2018-11-30, B from 2021-01-30, both to 2026-08-31.
**Since 2022 the rule brings less than the plain pair, but no less than standing aside on days drawn at random (the middle random calendar loses 0.15 too): the lead picks days no better and no worse than chance** (reworded after the checker's part 38; I had written "standing aside does harm"). The rule less the plain pair (error):

| | All | 2018-21 | 2022-26 | A without 2021 |
|---|---|---|---|---|
| A | -0.06 (0.08) | +0.10 (0.18) | **-0.17 (0.05)** | -0.10 (0.07) |
| B | -0.04 (0.10) | +0.60 (0.47) | -0.16 (0.10) | - |
| C, Kraken's coins, information | - | - | -0.25 (0.09) | - |

- 28 and 180 days do not change the sign: less than the plain pair on A and B, over all and since 2022 (-0.06 to -0.26). 28 days counts as looked at.
- **The calendar moved at random does as well 31 times of 100 over all, 64 of 100 since 2022 on A; 58 and 85 on B; 94 on C.** The rule has no skill in choosing its days.
- **By year, rule less bot on A:** 2020 +0.20, 2021 **-0.36** (plain -0.63), 2022 +0.13, 2023 +0.17, 2024 +0.24, 2025 +0.19, 2026 -0.03. 2018-19 (paper): +0.04 (0.28).
**The seasons, one by one** (points the average coin gained on bitcoin; avoided by standing aside):

| A | Size | Avoided | Out on | | B | Size | Avoided | Out on |
|---|---|---|---|---|---|---|---|---|
| Dec 2018 - Apr 2019 | 52 | 23 | 18 Dec | | Jan - Jun 2021 | 224 | 165 | 30 Jan |
| Sep 2019 - Feb 2020 | 46 | 25 | 4 Nov | | Jun - Sep 2021 | 57 | 39 | already |
| May - Aug 2020 | 80 | 53 | 26 May | | May 2022 - Feb 2023 | 98 | 24 | 16 Jun |
| **Jan - May 2021** | **173** | **122** | 29 Jan | | Jun 2023 - Mar 2024 | 58 | 29 | 9 Sep |
| May - Jun 2021 | 32 | 32 | already | | Nov - Dec 2024 | 50 | 27 | 25 Nov |
| Jul - Sep 2021 | 40 | 2 | 18 Aug | | May 2025 | 30 | 10 | 10 May |
| Oct 2021 - Jan 2022 | 34 | 34 | already | | Jun - Sep 2025 | 33 | -1 | 16 Jul |
| May - Aug 2022 | 48 | 11 | 29 Jul | | Mar - Jun 2026 | 42 | 26 | 16 Apr |
| Oct - Dec 2023 | 31 | 15 | 15 Nov | | | | | |
| Nov - Dec 2024 | 40 | 11 | 8 Nov | | | | | |
| Apr - May 2025 | 32 | 10 | 10 May | | | | | |
| Jun - Jul 2025 | 36 | 20 | 11 Jul | | | | | |

- On A it avoids 358 of the 644 points of the 12 seasons, but only 67 of 187 in the five since 2022. **And it misses 342 points the opposite earned on the 570 other days it stood aside: about what it saved.** On B 319 of 592 avoided, 228 missed. Going in and out costs 4 to 6 points a year besides.
- Why: since 2022 the seasons are short (one to three months). After 90 days of lead the season is mostly over, and what follows is the coins falling back: the days the opposite earns.
- It also drops bitcoin on days when bitcoin gained: 18 points a year on A, 22 on B.
**Beside:** filled one day late +0.07 on A and -0.09 on B over all; an hour late, 2022-26, A +0.13; without the months where a coin stops +0.07 and -0.08; 90-day blocks the same errors. No sign changes.
**The FACT and what could be HAD, on B:** the fact does not hold there (the plain pair -0.02 (0.13) over all, +0.11 (0.14) since 2022); and it could not have been had on Kraken (part 3).
**Expected against found:** out a third of the days: 38 %. 2021 from -0.63 to -0.25: -0.36. A since 2022 +0.22: +0.14. All +0.17: +0.08. B +0.12: -0.05. I guessed it would miss; it misses by more.

## What this dig says (part 5)
1. **Two variants read, both miss. Dig 19 is closed.** The plain pair: +0.14 (0.11) over all on A, -0.02 (0.13) on B. The rule: +0.08 and -0.07.
2. **No coin took over 2 % of the account in these years,** at the worst moment, on the mark, with 60 coins sold and set again each day. It is not "solved", as I had written: a coin like UNFI on the day B sold most would take 3.7 % (the checker), over the 3 % asked; and standing aside protects from no single coin.
3. **What is not solved is the season of small coins.** Their lead over the past 90 days does not say when to stand aside.
4. **What stays seen, not proven:** since 2022, on the most traded coins, the plain opposite lifts the bot by +0.31 (0.13), +0.26 (0.13) on Kraken's coins. It was found on those years; places 101 to 160 give +0.11 (0.14) and 2018-21 -0.11 (0.21). Only days nobody has read can tell. Nothing to trade.
**Checked:** the main lines made again by other code, whole tables in place of a loop by day (`again.py`): the eight figures the same to 0.01. The checker has not redone it yet.
**Three faults found and mended while reading, the marks untouched:**
- *Exchanges of tokens read as gains and losses.* COCOS (x 1000), DREP (x 100), BTCST (/10), SUN (/1000) on spot in 2021, BNX (/100) on perpetuals in February 2023: trading stopped 4 to 21 days and started again at that price. B's January 2021 showed a false rise of 1,294 times. All parts were run again: B's plain pair in 2021 goes from -0.11 to -0.76; everything else moves by 0.06 of Sharpe at most (part 2: 2023 +0.18 to +0.15) and in part 1 by 0.7 point a year over all, 3 in 2023. The tables hold the mended figures; the texts of parts 1 to 3 keep the first ones.
- *The 3 % check first skipped the months when B held under 30 coins,* UNFI's among them: now each month's list is the one held (asserted).
- *On the day of BNX's exchange the mark was still in the old coin:* the traded price is used there.
**Limits:** the bot's replay is flattered (its strategies were found knowing these years); to 2021 the sold side is paper; funding is not in the bot's days.

| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| The bot and its opposite held together: not shown better | plain +0.14 (0.11) of Sharpe over all, +0.31 (0.13) since 2022; on places 101 to 160 -0.02 (0.13) and +0.11 (0.14) | 2018-11 to 2026-08, 60 most traded, set again each day, a quarter of the risk | it earns when small coins fall behind bitcoin, loses when they lead for months | 2021: -0.63; other lists | days nobody has read | `opposites/RUN.md` |
| The small coins' lead of the last 90 days does not say when to stand aside | rule less plain pair -0.17 (0.05) since 2022; calendars at random as good 64 times of 100 | A and B, 2018-26 | since 2022 the seasons last one to three months: the lead shows when they end | it did save two thirds of early 2021 | not to be used as a switch | `opposites/RUN.md` |
| Selling 60 coins again each day kept each coin under 2 % of the account, not by a guarantee: one like UNFI on the largest day would take 3.7 % | most 1.1 % of the account (UNFI 1.9 % on places 101 to 160), pair at a 20 % worst fall | 2022-26 | a coin's losses add up in place of multiplying, and the sold side is 4 to 15 % of the account | a jump inside one day: 12 times the share | any book that sells small coins | `opposites/RUN.md` |

**Read again with the mended prices (17:50 Paris; `../later/RUN.md`, last part): a miss on A and B still.** Two faults of the shared files: exchanges of tokens (four more on spot, two names given to another coin), and five days of 2022 without a price for 47 perpetuals, which had emptied B's list of March 2022 (the checker saw the 31 days missing) and shifted L to June 2022.
| Sharpe (error) | A, all | A, 2022-26 | B, all | B, 2022-26 |
|---|---|---|---|---|
| Rule less bot | +0.09 (0.08) | +0.15 (0.12) | -0.08 (0.08) | -0.07 (0.11) |
| Plain pair less bot | +0.14 (0.11) | +0.30 (0.13) | -0.06 (0.13) | +0.06 (0.15) |
| Rule less plain pair | -0.05 (0.08) | -0.16 (0.06) | -0.02 (0.10) | -0.14 (0.10) |
| Random calendars as good as the rule, of 100 | 27 | 56 | 59 | 83 |

B now counts 2,040 days, March 2022 in. UNFI's day (1.9 % of the account) is now OUT in my calendar, as in the checker's. The tables hold these figures; the text above keeps those of the first reading. The checker's own rebuild (part 38): the miss holds on both, to 0.01 to 0.04.
