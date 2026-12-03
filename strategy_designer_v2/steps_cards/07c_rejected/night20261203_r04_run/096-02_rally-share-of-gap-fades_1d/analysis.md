---
line: 7.c no effect
backtest: 096-02_rally-share-of-gap-fades_1d
idea tested: 096-02_rally-share-of-gap-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5601 USD
---
## Findings
- **F1:** In the explore half the gradient runs against the idea: on 181 in-regime 5-day cases, the highest fifth of the gap-closed share (mean 0.57) ended +0.81 % above the coin's drift (raw +2.34 %), while the lowest four fifths (shares 0.04 to 0.27) ended −1.2 % to −2.0 %. The pooled slope was positive at every horizon: t 1.13 at 5 days, 0.51 at 10 days (90 cases) and 0.76 at 20 days (45 cases), matching the verdict's t of +1.35 over 1146 cases.
- **F2:** What the market did instead was keep falling where the rally stayed weak. Cases whose close sat near the 10-day low (lower half of the share) fell, in the short's direction, 1.37 % beyond drift over 5 days (t 0.96, 57 days), 2.48 % over 10 days (t 0.81, 28 days) and 6.76 % over 20 days (t 0.94, 12 days). The upper half's 20-day excess was +1.30 %, a rise.
- **F3:** Other measures of the same weak-rally end give the same picture. The lower half of the 10-day return gave a short excess of +1.39 % at 5 days and +6.38 % at 20 days, with day-grouped t 0.98 and 1.22. The lowest third of the 10-day return (mean −14.2 %) fell 2.46 % beyond drift over 5 days and 4.34 % over 10 days. The top quartile of the close's place in its 10-day range (0.79) was the only group that rose (+0.10 % excess, +1.57 % raw).
- **F4:** The pooled positive slope comes from the gap between windows, not from inside them. Inside windows the 5-day slope of excess return on the share was negative, the idea's direction, in 6 of 7 windows: w13 t −2.64, w18 −1.60, w3 −1.16, w9 −0.99. Only w12 (38 cases) was positive (t +1.20). Window mean excess returns ranged from −3.9 % (w9) to +5.7 % (w13).
- **F5:** The coins split. BTC (t −0.29) and XRP (t −1.55) leaned the idea's way at 5 days; LTC (t +1.53, 86 cases) and XMR (t +0.89) leaned against it. No coin reached |t| 2.
- **F6:** The tested idea's move is smaller than a trade's cost. Its total move per case was −0.11 % against a cost of 0.32 % (−0.3 times), and its unusual move +0.28 % (t 0.48). The book lost −25 % a year (Sharpe −0.44), so a follow-up needs a longer horizon with larger moves, such as the 20-day horizon of F2.

## Ideas
- `096-02.c1_weak-rally-keeps-falling` (from F1, F2, F6): In a falling, calm market, the smaller the share of the gap between a coin's 10-day low and its 200-day mean that its rally has closed by today's close, the more the coin falls over the next 20 days.
- `096-02.c2_calm-decline-momentum-continues` (from F2, F3, F6): In a falling, calm market, the larger a coin's fall over the past 10 days, the more it falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
