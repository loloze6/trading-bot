# Direction 27, savings: what money added and time do by themselves (2026-12-24)
Rules, levers and tests committed before the draws (`savings.py`). Every line: `tables/savings.json`, `tables/savings.md`. No strategy, no choice.

## In plain words
- **From 538 USD, what counts is money put in, not the bot.** 100 USD a month for 3 years: 4,138 put in; won 750 to 2,500 depending on the world. With nothing added: 180 to 630.
- **Time works, slowly.** 10,000 USD left alone wins 900 to 2,800 in 1 year, 3,300 to 11,600 in 3, 6,000 to 25,800 in 5.
- **Money added is safe to count on, money won is not.** In the "half" world, 1 time in 10 there is less than was put in after 3 years, for every start and every amount.

## Won, USD: middle (1 in 10 worst; 1 in 10 best), at today's size and the corrected cost
| Start | A month | Years | Put in | Like 2022-26 | Half of it | Like 2025-26 |
|---|---|---|---|---|---|---|
| 538 | 0 | 1 | 538 | 151 (19; 349) | 62 (-53; 235) | 50 (-30; 163) |
| 538 | 0 | 3 | 538 | 625 (249; 1,234) | 231 (-17; 634) | 176 (10; 415) |
| 538 | 0 | 5 | 538 | 1,419 (650; 2,821) | 445 (59; 1,150) | 325 (75; 713) |
| 538 | 100 | 1 | 1,738 | 320 (36; 746) | 134 (-120; 514) | 104 (-70; 357) |
| 538 | 100 | 3 | 4,138 | 2,497 (992; 4,879) | 980 (-129; 2,720) | 752 (-9; 1,792) |
| 538 | 100 | 5 | 6,538 | 7,881 (3,677; 14,802) | 2,782 (247; 6,916) | 2,022 (371; 4,442) |
| 538 | 300 | 1 | 4,138 | 653 (55; 1,557) | 271 (-270; 1,090) | 211 (-159; 759) |
| 538 | 300 | 3 | 11,338 | 6,225 (2,405; 12,155) | 2,472 (-402; 6,922) | 1,890 (-72; 4,596) |
| 538 | 300 | 5 | 18,538 | 20,302 (9,425; 37,916) | 7,286 (499; 18,190) | 5,275 (892; 11,648) |
| 538 | 1,000 | 1 | 12,538 | 1,815 (118; 4,411) | 746 (-797; 3,109) | 582 (-476; 2,166) |
| 538 | 1,000 | 3 | 36,538 | 18,554 (6,872; 36,605) | 7,231 (-1,645; 20,847) | 5,281 (-718; 13,557) |
| 538 | 1,000 | 5 | 60,538 | 60,135 (26,882; 113,856) | 20,752 (-210; 54,417) | 13,628 (308; 32,951) |
| 10,000 | 0 | 1 | 10,000 | 2,798 (351; 6,483) | 1,153 (-980; 4,366) | 923 (-554; 3,035) |
| 10,000 | 0 | 3 | 10,000 | 11,555 (4,632; 22,698) | 4,299 (-321; 11,747) | 3,275 (191; 7,702) |
| 10,000 | 0 | 5 | 10,000 | 25,794 (12,000; 50,658) | 8,234 (1,091; 21,001) | 6,033 (1,399; 13,052) |
| 10,000 | 100 | 1 | 11,200 | 2,974 (374; 6,862) | 1,231 (-1,041; 4,633) | 981 (-588; 3,226) |
| 10,000 | 100 | 3 | 13,600 | 13,349 (5,443; 26,056) | 5,044 (-351; 13,664) | 3,848 (221; 8,965) |
| 10,000 | 100 | 5 | 16,000 | 31,750 (14,978; 61,381) | 10,425 (1,428; 26,154) | 7,564 (1,796; 16,201) |
| 10,000 | 300 | 1 | 13,600 | 3,321 (424; 7,628) | 1,383 (-1,162; 5,168) | 1,091 (-667; 3,594) |
| 10,000 | 300 | 3 | 20,800 | 16,840 (6,865; 32,915) | 6,417 (-546; 17,567) | 4,800 (151; 11,362) |
| 10,000 | 300 | 5 | 28,000 | 43,258 (20,237; 82,725) | 14,447 (1,553; 36,268) | 10,085 (1,956; 22,226) |
| 10,000 | 1,000 | 1 | 22,000 | 4,463 (518; 10,345) | 1,849 (-1,644; 7,069) | 1,431 (-972; 4,870) |
| 10,000 | 1,000 | 3 | 46,000 | 28,663 (11,177; 56,294) | 10,825 (-1,916; 30,854) | 7,669 (-907; 19,446) |
| 10,000 | 1,000 | 5 | 70,000 | 81,749 (37,184; 154,248) | 27,197 (539; 70,674) | 17,335 (551; 41,893) |

## Which lever counts most, over 3 years
Money won, middle result (1 in 10 worst). First line: as it is.
| Lever, one at a time | From 538, nothing added: like 2022-26 | Half | Like 2025-26 | From 10,000 and 300 a month: like 2022-26 | Half | Like 2025-26 |
|---|---|---|---|---|---|---|
| **as it is** | 625 (249) | 231 (-17) | 176 (10) | 16,840 (6,865) | 6,417 (-546) | 4,800 (151) |
| 100 USD more a month | 2,497 (992) | 980 (-129) | 752 (-9) | 18,586 (7,528) | 7,085 (-689) | 5,263 (41) |
| 10,000 USD more at the start | 12,160 (4,881) | 4,529 (-339) | 3,451 (201) | 27,395 (10,885) | 10,087 (-1,179) | 7,299 (-180) |
| costs of 6 bps instead of 9.5 | 839 (394) | 299 (28) | 290 (98) | 22,556 (10,861) | 8,320 (767) | 7,973 (2,656) |
| a size of 1.6 times today's | 1,235 (417) | 378 (-45) | 281 (0) | 30,994 (10,725) | 9,815 (-1,599) | 6,805 (-667) |
| a second book, same total swing | 1,105 (570) | 378 (79) | 280 (87) | 29,354 (15,538) | 10,557 (2,255) | 7,825 (2,460) |
| a second book, both at full size | 2,008 (925) | 577 (102) | 415 (114) | 50,111 (23,877) | 15,404 (2,700) | 10,871 (2,944) |

Worst fall on the way, middle: 13 to 19 % as it is, 20 to 30 % at 1.6 times, 11 to 17 % with a second book at the same swing, 15 to 24 % with both at full size.
- **From 538: the start, by far**, because it is by far the most money put in. The account is too small for any percentage to matter.
- **From 10,000 and 300 a month: the second book at full size**, in the three worlds. At the same total swing it earns about as much as a size of 1.6 with half the fall, and its bad case is better than today's in every world; the larger size's bad case is worse in two of three.
- **Lower costs weigh more when the gain is thin:** +66 % of the money won like 2025-26, +34 % like 2022-26 (from 10,000). They improve every bad case, at no added risk.

## Read with care
- No second book as good as the bot and unlinked to it exists today: that line says what finding one would be worth.
- Expected before: 100 a month would win under 1,000 in 3 years (wrong in the good world: 2,497); the cost lever would be nearly the smallest (wrong from 10,000 USD).
- "Like 2022-26" carries the dear costs of 2022 and 2023 (13 to 15 bps; 9.6 in 2026): a little hard. "Half" halves the gain after costs, not the swings.
- 5 years are drawn from 56 months of days, or 20 for "like 2025-26": the future can differ more than these ranges say.
- Not in it: taxes, the euro, falls inside the day, the live bot's stop at a 40 % fall, orders too small to round at 538 USD.

## Checks
- `outlook.py`'s published table comes back exactly at its old cost (42 of 42 lines), and my own walk gives the same money on its draws (21 of 21).
- The corrected days give +47.3 % a year with 250 USD orders and +36.7 with 2,500, as `cost_by_year.py` publishes.
- With no average gain in the days, the average end is the money put in: 4,148 +/- 12 for 4,138 after 3 years.
- Two other sets of draws (10,000 USD and 300 a month, 3 years): middle 16,781 and 16,965 against 16,840; half 6,361 and 6,494 against 6,417; like 2025-26 4,867 and 4,849 against 4,800.
