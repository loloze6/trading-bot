# E3: rule 5 shares a box's money by gain per day held: the reading (2026-12-10)

Expected outcomes: `expected.md` (committed before the run, 63a6002e0a7). Script `e3.py`, test `test_e3.py`, result
`e3.json` (227 s, pinned venv). Nothing shared changed. Gains read on 2016-2021 (`chosen_on`), judged from 2022-01-01.

## The answer
**E3 does not help.** Judge's frame: the return at the accepted fall is a little higher on all years (+41.7 % against
+41.0 %) and **lower from 2022 (+21.2 % against +22.4 %)**: "does not help". The cause: **a strategy's gain per day held
in a box on 2016-2021 says nothing about its gain there on 2022-2026** (rank correlation 0.02 over the 60
strategy-box pairs). E3 shifts the money by a ranking that does not carry over.

## Expected against what happened
| # | Expected | Happened |
|---|---|---|
| D (run card) | E3 helps less than E1 or loses return | **loses return from 2022** (-1.2 points at the accepted fall); E1 is measured in another session |
| E3-0 | 16 admitted (the live 15 + 028-04.b1) | **yes**, 16 |
| E3-1 | gain read on every day = `boxes.csv` `return` | **yes**: 192 strategy-box rows, 0 differences |
| E3-2 | not the risk factor's trap: rank corr with the share of days held between -0.3 and 0.3; weights within a factor 10 | **trap avoided** (corr -0.22 on pairs, -0.18 on weights; the risk factor's form, 1 / swing over every day, gives -0.96 on the same 16); **but the weights span a factor 71**, not 10 (1 at 0) |
| E3-3 | gain rises with position size (corr > 0.5) | **no**: -0.07. Gain moves somewhat with the swing on days held (+0.35) |
| E3-4 | most gains have t below 2 | **about half**: 29 of 60 pairs |
| E3-5 | higher on all years, not from 2022 | **yes**: +41.7 % vs +41.0 % on all years, +21.2 % vs +22.4 % from 2022 |
| E3-6 | the variant puts at least 2 at 0 | **yes**, 3 at 0; it is far worse (+13.8 % / +7.5 %) |

## The weights (today's rule 5 against E3, the 16 admitted)
| Strategy | Boxes | Most crowded box (n) | Today | E3 | Variant (smallest share) | Days held 2016-21 |
|---|---|---|---|---|---|---|
| 074-01.b1.d2 | 3 | 5 | 0.200 | **0.427** | 0.427 | 4 % |
| 077-01.b1 | 1 | 3 | 0.333 | 0.351 | 0.351 | 1 % |
| 026-03.d3.d1.d1 | 3 | 11 | 0.091 | **0.271** | 0.072 | 7 % |
| 030-03.b1.b2.d1 | 5 | 11 | 0.091 | 0.151 | 0.063 | 6 % |
| 032-01.b1.b1.e2.d1.d1.d2 | 2 | 11 | 0.091 | 0.131 | 0.007 | 68 % |
| 092-01.e1.e1.e1 | 5 | 11 | 0.091 | 0.130 | 0.041 | 20 % |
| 011-01.b2.b1.d1 | 3 | 11 | 0.091 | 0.113 | 0 | 10 % |
| 031-01.g1.g1.g2.g1.d1 | 5 | 11 | 0.091 | 0.102 | 0.015 | 13 % |
| 031-01.g1.g1.g1.g3 | 3 | 9 | 0.111 | 0.097 | 0.097 | 8 % |
| 067-02.b1.b1.d3 | 2 | 10 | 0.100 | 0.081 | 0.046 | 13 % |
| 001-01.a1.c1 | 5 | 11 | 0.091 | 0.081 | 0.039 | 51 % |
| 026-04.b2.d1.d2.d2 | 4 | 5 | 0.200 | **0.013** | 0.013 | 1 % |
| 018-05.b1 | 4 | 11 | 0.091 | **0.009** | 0.009 | 46 % |
| 028-04.b1 | 5 | 11 | 0.091 | **0.007** | 0 | 22 % |
| 031-01.g1 | 5 | 11 | 0.091 | **0.006** | 0.006 | 7 % |
| 011-01.b2.b2.b1.d3.b1 | 5 | 11 | 0.091 | **0** | 0 | 6 % |
| Sum | | | 1.944 | 1.969 | 1.186 | |
Most money in one box: 1.0 for today and E3 (falling calm long), 0.52 for the variant. Two boxes (rising agitated
short, falling agitated short) had no strategy earning above 0 on 2016-2021 and were shared equally.

## The numbers
Judge's frame (`replay.judge_rows`: `judge.evaluate` on the live book, sized to the 40 % accepted fall on all years):
| | Return at the accepted fall, all years | ... from 2022 | Calmar all / from 2022 | Worst fall all / from 2022 | Sharpe all / from 2022 | Size |
|---|---|---|---|---|---|---|
| Today's rule 5 | +41.0 % | **+22.4 %** | 2.58 / 1.38 | 17.5 % / 17.5 % | 2.20 / 1.44 | 0.865 |
| E3 | +41.7 % | **+21.2 %** | 2.54 / 1.30 | 15.8 % / 15.8 % | 2.11 / 1.30 | 0.969 |
| Variant (smallest share) | +13.8 % | +7.5 % | 1.77 / 0.96 | 8.0 % / 8.0 % | 1.78 / 1.00 | 0.911 |

Combine's own measures (step 11, `update.measure`, common records, 25 coins; the same functions from 2022):
| | Sharpe all (holding 1.06) | Yearly at a 20 % fall, all | Worst fall all | Sharpe from 2022 (holding 0.15) | Yearly at a 20 % fall from 2022 | Ready |
|---|---|---|---|---|---|---|
| Today's rule 5 | 2.006 | +57.8 % (x 2.47) | 8.5 % | 1.185 | +24.9 % (x 2.47) | yes |
| E3 | 1.995 | +61.2 % (x 2.81) | 7.4 % | 1.121 | +25.1 % (x 2.81) | yes |
| Variant | 1.711 | +37.2 % (x 4.76) | 4.5 % | 0.772 | +13.4 % (x 4.76) | yes |
Step 11 rescales each period on its own fall (from 2022 too), so it is not the judge's verdict. There, E3 roughly ties
today from 2022 (+25.1 % vs +24.9 %) while its Sharpe is lower (1.12 vs 1.19).

## Why it fails (examples from `e3.json`, `pairs`)
1. **The gain does not carry over.** 026-04 in falling calm short: +2.5 bp a day held on 2016-2021 (22 days), +92 bp on
   2022-2026. E3 gives it 0.013 instead of 0.2, and it is the working short. 026-03 in falling calm short: +109 bp
   (77 days), then -13 bp, and E3 raises it from 0.091 to 0.271. Within the 8 boxes holding 3 or more strategies, the
   rank correlation between the two periods runs from -1.0 to +0.6.
2. **The most crowded box decides alone, even where the strategy barely trades.** With equal shares that box only caps
   the weight. With shares it can zero a strategy: 011-01.b2.b2.b1.d3.b1 earns +76 to +159 bp in 4 of its 5 boxes, but
   its most crowded box (falling calm long) holds 10 of its days before 2022, at -21 bp. So its weight is 0.
   018-05.b1 (0.009) and 028-04.b1 (0.007) are cut the same way, in falling calm long.
3. **The risk factor's trap is avoided, but its effect comes back in part.** Gain per day held does not measure
   rarity (-0.22). Yet the strategies with few days per box have the noisiest gains and so the extreme shares: E3's
   top weights went to 074-01 (4 % of days held) and 026-03 (7 %).

## What I would change in the proposal
- **Do not adopt E3**, in this form or with another way of picking the box. The input itself, gain per day held per box
  on 6 years, does not rank the strategies on the next 4 (rank corr 0.02). Any weighting proportional to it reads
  noise. Keep rule 5's equal shares.
- If a weight by gain is tried again, two fixes come before any test: (a) one weight from where the strategy trades,
  each box counted by its share of the strategy's days held, not one box by how many strategies it holds; (b) the
  gain shrunk toward the box's average by its evidence (its t), so 22 days at +160 bp do not take 95 % of a box. I
  have not built or measured either: they would be a new run with its own expected outcomes.
- For the run card's mechanism (a candidate weaker than its box peers lowers the Calmar), this result says that
  **"weaker", read on 2016-2021, does not stay weaker**. E1's bar reads the same measure, so its session should be
  read with this correlation in mind.

## Untested
The two fixes above; another `chosen_on` split; any of this on the unseen or final coins.
