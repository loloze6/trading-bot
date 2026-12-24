# Frozen rule: the vote of the daily ideas (written 2026-12-24; not to be touched)
**In plain words:** every daily idea ever tried, failures in, says each midnight whether it is long or short. All have one equal voice. The bet is their average, on the average coin.

| Figure | Fixed at |
|---|---|
| Who votes | the 573 daily ideas of `tables/frozen_vote.csv`, all those with 100 days held before 2022; none is added, none leaves. An idea without a position that day is left out of the average |
| A voice | (its mean position over its coins at 00:00 UTC, less its `mean before 2022`) / its `swing before 2022`: both in that file |
| The vote | the average of the voices. **The plain trend stays in**: it was taken out only after it was seen to fail |
| The position | vote / the vote's swing before 2022 (`tables/frozen_vote.json`), held within -2 and 2 |
| The bet | from 01:00 UTC to 01:00 UTC the next day, that position in the average of the 25 coins of `fast.COINS`, equal parts |
| Costs | each coin's true cost of the year on what is traded, 2.37 bps a day paid by a long, nothing received by a short |
| THE JUDGE | the yearly Sharpe of its net days against 0, one side, 5 in 100, read ONCE at the number of days below |
| REFUTED | the net sum is under 0 at that number of days |
| Beside, not judged | the same vote of the ideas named after a fall or a weekend (`family` in the file); the vote with the trend out |

**How long.** Years = (2.48 / Sharpe)^2, right 8 times in 10. A true Sharpe of 1: **6.2 years, 2,246 days**. 1.15, the one seen since 2022: 4.7 years. 2: 1.5 years. 0.5: 24.6 years.

**What a paper run would log**, for each of the two frozen rules, one line a day, starting on the first midnight after the run is approved, never earlier days:
| Vote | Bitcoin leads (`frozen_bitcoin_leads.md`) |
|---|---|
| day; number of ideas that spoke; vote; position; traded; the 25 coins' prices at 01:00; the day's gain before costs, costs, funding, net | day; coins with data; share hot; hot or not; first hot midnight of a stretch or not; bitcoin's lead; bet open or not, since when; the 25 coins' prices at 01:00; the bet's gain, costs, funding, net when it closes |
Any missing figure is logged as missing, and the day is kept.

**Known against it when written:** the ideas' writers had 2018 to 2025 in front of them; only 161 of 602 daily ideas reach 2026; it lost in 2025. **No live code goes with this file. The days since 2026-09-01 are not read.** They wait for the operator's word.
