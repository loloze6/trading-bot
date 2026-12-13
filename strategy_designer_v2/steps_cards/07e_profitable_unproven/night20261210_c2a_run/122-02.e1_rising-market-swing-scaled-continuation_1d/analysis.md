---
line: 7.e profitable but not proven
backtest: 122-02.e1_rising-market-swing-scaled-continuation_1d
idea tested: 122-02.e1_rising-market-swing-scaled-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4400 USD
---
## Findings
- **F1:** Most of the book's gain in the rising regime is the market's own rise. Over 4735 rising coin-days the book earned 19.3 bps a day. Of that, 10.2 bps is the market part: a mean position of 0.28 times the coins' mean daily return, while holding the coin returned 53.0 bps a day. Only 9.1 bps is timing, with a t of 2.2 on daily coin-days that are not independent.
- **F2:** The gain sits in two bull years. 2017 summed 4.08 and 2021 summed 4.54 of book return, against 0.01 to 0.43 in each of 2016, 2018, 2019 and 2020. Holding the coin in those two years returned 129 and 83 bps a day, against 6 to 10 bps in 2016, 2019 and 2020 and -45 bps in 2018.
- **F3:** The book also rests on a few coins and trades. ETH (3.60), LTC (1.71), DOGE (1.58) and XMR (1.08) carry most of the summed return; ALGO, ATOM and BCH earn about 3 bps a day. The top 5 % of 1465 trades hold 9317 of the 12632 net-profit points.
- **F4:** The timing is a sign effect, not the graded effect the idea claims. On the rising 5-day grid, cases after a rise end +3.49 % above drift and cases after a fall end -0.27 % (Welch t 2.29, 763 cases). Yet the slope of the excess return on the swing-scaled rise has a day-clustered t of only 1.13 (391 cases, 114 days). Among rises alone the slope is -0.003 (t -0.16). Outside 2017 and 2021 the slope is 0.005 (t 0.47).
- **F5:** Neither the 10-day nor the 20-day horizon rescues the idea. At 10 days the clustered slope has t 1.02 (172 cases, 50 days), falling to t -0.44 outside 2017 and 2021. At 20 days the slope t is 0.63.
- **F6:** In rising agitated markets, rises made on heavy volume did worse, not better, over the next 5 days. Among 5-day rises the slope of the excess return on the rise × log 5-day volume ratio is -0.020 (clustered t -5.43, 82 cases, 36 days), and on the volume ratio alone -0.022 (t -1.85). The rise size alone gives -0.036 (t -1.81), and outside 2017 and 2021 the volume slope is about 0 (t -0.33, 90 cases).
- **F7:** The sign of the volume effect depends on how volume is measured. With one-day volume against its 30-day median, rises in the light, middle and heavy volume terciles end +0.62 %, +2.53 % and +4.90 % above drift (t 0.49, 1.48 and 1.69). With 5-day volume against its 60-day median, the light tercile outside 2017 and 2021 ends -5.54 % (t -1.47) and the heavy one -0.70 % (t -0.38). So no volume reading here is stable enough to carry a long.

## Ideas
- `122-02.e1.e1_agitated-uptrend-volume-exhaustion-fade` (from F6, F7, F4): In a rising, agitated market, the more a coin's 5-day rise was made on heavy trading against its own usual volume, the lower its return over the next 5 days, as late buying exhausts itself.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
