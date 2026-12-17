---
line: 7.b inconclusive
backtest: 134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide_1d
idea tested: 134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3796 USD
---
## Findings
- **F1:** Step 5's main measure sits on the predicted short side and only just misses the bar. The unusual 20-day move is +6.00 % per case, t 1.99998, on 81 cases over 45 days. It is 19.4 times the 0.31 % cost of a trade, so the problem is evidence, not size. My own rebuild of the situation on the explore windows gives only 13 non-overlapping cases on 9 days, at +19.7 % (t 2.83), so this data holds very few independent cases.
- **F2:** The evidence is narrow in coins and time. Of the 13 rebuilt cases, 11 are on LTC (5, mean +27.1 %), XMR (6, +18.0 %) and XRP (1, +23.2 %), and 9 fall in 2018 (mean +23.1 %). The only 2021 case, on DOGE, lost 10.7 %. Most of the 12 coins add no cases because they spend little time in falling calm, and four of them (CRV, GRT, FIL, ALGO) are not in the available data at all.
- **F3:** The grading the idea names, a sharper first fall bringing a larger later fall, shows in the rebuilt cases but not in step 5's median split. The Spearman correlation of fall size with the short-side move is -0.59 (p 0.03), and the sharpest tercile averages +40.2 % against +1.7 % and +12.1 % for the others (5, 4 and 4 cases). Step 5's sharper-minus-milder difference is -1.8 %, so with so few days the grading cannot be told from noise.
- **F4:** The theory's two controls point the brief's way, but they are also thin. A sharp fall followed by a rebound earns +2.7 % over 20 days (t 0.74, 14 cases). A two-day slide with no sharp fall still earns +7.3 % (t 2.02, 33 cases), against +19.7 % for the tested situation, so part of the effect is a plain slide in falling calm. Over all falling-calm bars the 20-day short-side unusual move is +3.5 % (t 1.12, 64 cases).

## Ideas
- `134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins` (from F1, F2, F3): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move and is not followed by a rebound within two days, the sharper that one-day fall (measured in usual daily moves), the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
