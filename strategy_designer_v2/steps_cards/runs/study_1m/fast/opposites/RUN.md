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
