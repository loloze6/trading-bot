# Dig 20 `carry`: what funding earns by itself, with no bet on the price (2026-12-25, 20:00 Paris; events session)
The coin is held on spot, its perpetual is sold for the same amount: the price cancels, the seller receives the funding (and pays it when it is under 0).
**Order (brief):** parts 1 and 3 first. If they kill it, stop. **Mark, from the brief, not changed:** above the dollar interest by 2 points a year in each of 2022, 2025, 2026 and over all, all costs in, no day worse than -1 % of the account. One form: BTC and ETH, half each.

## Written before any figure of mine
Known already: the design session's funding by year, 2020 to 2026: 22, 34, 2.5, 8, 12.5, 5, 2.3 % (no price, no cost).
**Part 1, how it is counted.** Kraken's public pages and lists only. For 1 dollar of account: a part p is turned into coins and the same amount of the perpetual sold; the bot trades on what is left as margin. For p = 25, 50, 75, 100 %, and prices x 2, x 1.2, x 0.8, x 0.5 in a day with no action taken: margin value (coins after haircut, less the dollars lost by the short), margin asked by the pair and by the bot at its live size, what is left.
 It is possible at p if, after a day x 2 and after a day x 0.5, margin is still over what is asked, with the bot at its largest size on record.
**Expected, part 1:** coins are accepted at 90 to 98 % of their value; the hidden price is the dollars: a price that rises leaves a debt in dollars, which must be paid by selling coins or bears interest. Possible at 50 %, not at 100 %.
**Part 3, how it is counted.** By calendar year (2026 to 08-31): sum of each funding payment, BTC and ETH half each (Binance's to 2022-03, then both Binance's and Kraken's own), less the US 3-month Treasury bill (treasury.gov, each day's rate of the day before). No price, no cost: so this is the MOST the pair can give. **It kills the idea if 2022, 2025 or 2026 is under +2 points before any cost.**
 Beside, because it is a different question: dollars that must stand as the bot's margin and earn nothing there. For them the comparison is with what Kraken pays on them, not with a Treasury bill. Shown, not judged by the mark.
**Expected, part 3:** above the bill, points a year, 2020 to 2026: +22, +34, +0.5, +3, +7.5, +1, -1.5. So 2022, 2025 and 2026 all miss before any cost, and the idea is killed on its mark. Kraken's own rates: within 3 points a year of Binance's, sign unknown.
**Why this can't leak:** a payment counts on the day it is paid; the bill's rate is the day before's; nothing after 2026-08-31 enters a result; nothing is chosen.

# Result (2026-12-25, 20:10 Paris): **killed by part 3, before any cost. Parts 2, 4 and 5 were not run; no pair was computed, no price was read.**
## Part 3: above what a dollar earns at rest (`above.py`, `tables/above.md`)
| % a year (2026 to 08-31, at its yearly pace) | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | all |
|---|---|---|---|---|---|---|---|---|
| Funding received, BTC and ETH half each (Binance) | 22.3 | 34.1 | 2.5 | 8.1 | 12.4 | 5.0 | 2.1 | 12.9 |
| Kraken's own, from 2022-04 | | | **-7.6** | 9.2 | 15.9 | 5.8 | 2.3 | 6.0 |
| US 3-month Treasury bill | 0.4 | 0.0 | 2.0 | 5.2 | 5.1 | 4.2 | 3.7 | 2.9 |
| **Left above the bill** | +21.9 | +34.0 | **+0.4** | +2.9 | +7.3 | **+0.9** | **-1.6** | +10.0 |
| **Left above the bill, Kraken's own** | | | **-10.2** | +4.0 | +10.8 | **+1.6** | **-1.4** | +1.8 |
- **The mark asked +2 points in 2022, 2025 and 2026: all three miss, with no cost charged.** Costs can only lower it. The +10 "over all" is 2020 and 2021.
- Expected: +22, +34, +0.5, +3, +7.5, +1, -1.5. Right on all seven. The study session expected 2023 and 2025 under 0: they are a little over, before costs.
- The seller PAYS on 27 days of 100 in 2022 and 31 in 2026, 5 or 6 in the other years; on Kraken 72 in 2022, 34 in 2026, 6 to 12 between. Worst 30 days: -0.8 % of the pair; Kraken -2.7 %.
- Why: funding is what buyers pay to hold more than their money. It is high when many want to (2020, 2021, early 2024) and near the interest of the dollar or under it otherwise. So it pays most in the years when the bot does well, least in the hard ones.
- **Corrected the same evening:** I first wrote that Kraken's own rates exist in public only from 2025-11-26. Wrong: checker B found its public export, from 2022-03-22. It makes the verdict harder: on Kraken the seller would have PAID 7.6 % a year in April to December 2022. To 2022-09-29 its rows are 4 hours apart, and the file does not say if they are per hour (used above) or per 4 hours (then -7.2). **Settled since: per hour** (`KRAKEN_FUNDING.md`).

## Part 1: can the coins be the bot's margin? By the rules, yes (`margin.py`, `tables/margin.csv`)
Kraken's pages for European clients, read today: bitcoin and ether count for 99 % of their value; to open 10 %, to keep 5 %; the coin held is not set against the perpetual sold; a loss not covered by dollars bears 0.0025 % an hour (**21.9 % a year**); paid by turning coins into dollars at 0.2 %.
| Of the account turned into coins, bot at its worst size (2.18 x) and 10 % lost | Price as it is: loss left before Kraken closes | Price x 2 | Price x 0.5 | Debt in dollars after x 2 |
|---|---|---|---|---|
| none | 79 % | 79 % | 79 % | 0 |
| half | 76 % | 73 % | 78 % | 10 % of the account |
| three quarters | 75 % | 70 % | 77 % | 60 %: costs 13 % a year until coins are sold |
| all | 73 % | 67 % | 76 % | 110 %: 24 % a year |
- **Margin is no obstacle, even with all of it in coins** (I had expected it to be). **The dollars are:** a rise leaves the gain in coins and the loss in dollars. With 10 % lost by the bot, 75 % in coins bears a rise of 20 % without a debt; 45 % bears a doubling.
- A fall costs nothing here: the short earns dollars.
- **One obstacle outside Kraken's rules:** the live bot reads every position of its account and brings each coin to ITS target. A BTC or ETH short held beside it is the same contract as its own: it would trade it away. It would need a change of the live bot, or a separate account, and then the margin is no longer shared.

## The other question: dollars that must stay as margin and earn nothing
Against 0 instead of the bill, the pair gives on Kraken 2.3 % a year in 2026 and 5.8 in 2025, before costs, and loses 7.6 in 2022: on 540 USD with three quarters in coins, **about 9 USD a year at 2026's rate**; on 10,000 USD, about 170.
- Kraken's dollar rewards (USDC, USDG: 2 % for all, more for subscribers) are not offered in the European Economic Area by its own page. Whether it pays anything on idle euros or dollars there: not found.
- But few dollars must stay: the bot at its worst size asks 22 % of the account to open and 11 % to keep. The rest can leave Kraken and earn the bill (3.7 % in 2026) with no pair at all, at the price of more losses in proportion on what stays. That beats the pair in 2022 and 2026, and nearly equals it in 2025.

| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **What funding pays by itself is hardly more than a dollar's interest, but for the years of rush** | above the 3-month bill, points a year, before costs: +21.9, +34.0, +0.4, +2.9, +7.3, +0.9, -1.6 | 2020 to 2026-08, BTC and ETH, Binance's rates; Kraken's own from 2022-04: **-10.2**, +4.0, +10.8, +1.6, -1.4 | guess: it is the price of borrowed longs, and falls to the dollar's rate when few want them | before every cost; sums of rates, no pair run; no error given: 7 years are 7 cases | do not open the pair; at most a watch: funding more than 10 points above the bill | `carry/above.py` |
| **Kraken lets coins stand as the bot's margin nearly whole; what lacks after a rise is dollars, at 22 % a year** | 99 % counted; three quarters in coins bears +20 % and a bot 10 % down with no debt | rules read 2026-12-25 | measured on the rules | rules change; one page (general, not European) gives 2 to 3 % instead of 1 | any idea that would hold coins on the bot's account | `carry/margin.py` |

**Not covered:** the gap between spot and perpetual, all costs, a tax, two exchanges against each other (part 5): not needed once the mark is missed before costs. Smaller coins: the brief names one form, and the design session saw that the best payers do no better since 2022.
Scripts: `fetch.py`, `above.py`, `margin.py`. Pages read: support.kraken.com `collateral-currencies-eea`, `multi-collateral-derivatives-contracts-eea`, `4844392809620` (fees), `4844463246100` (margin), `stablecoin-rewards`, `introduction-unified-wallet`, `interest-and-conversions-unified-wallet`.

**Checker B, on its own, before seeing this result** (`checker_b/carry_check/TRAPS.md` on its branch): the same funding by year (22.4, 34.1, 2.5, 8.1, 12.5, 5.1, 2.3) and the same conclusion once the short rate is in. Its figures, not mine: with all the coins sold and never set equal again, the 22 % a year on the dollar debt cost 7 to 16 % a year in 2023 and 2024, as much as the funding; set equal each month, 0.4 to 3.7 % a year plus the trading. Spot fee at the lowest step 0.40 to 0.80 %, from a July survey, to be checked again.
So the 9 USD a year above is a ceiling: a single purchase and sale of 405 USD of coins at 0.40 % costs 3.
