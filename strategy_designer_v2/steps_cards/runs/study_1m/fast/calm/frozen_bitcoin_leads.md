# Frozen rule: a rise that bitcoin leads (written 2026-12-24, before any figure with its cut at 0; not to be touched)
**In plain words:** when the coins are agitated and rising, and bitcoin has risen more than they have, buy the average coin for five days.

| Figure | Fixed at |
|---|---|
| Coins | the 25 of `fast.COINS` that have a Binance dollar perpetual (`calm/bars.py`); the average coin = their equal mean |
| Clock | read at 00:00 UTC on hourly closes up to then |
| A coin is agitated | its mean hourly \|move\| of the last 24 hours over that of its last 720 hours is above the highest-fifth limit: the 80th of 100 of all coins' hourly ratios over the 365 days before the month (`look1.limits`) |
| A coin is hot | agitated, and its close above its close 720 hours before |
| The market is hot | a quarter or more of the coins with data are hot |
| A stretch begins | on the first hot midnight that comes more than 5 days after the last hot midnight |
| Bitcoin leads | bitcoin's log move of the last 720 hours less the average coin's (sum of log(1 + mean hourly move)) is **above 0** |
| The bet | at 01:00 UTC, buy the average coin, one unit in equal parts; sell 120 hours later. Nothing else: no stop, no second entry, no short |
| Costs | the true cost of the coin and year, in and out, and the funding paid |
| THE JUDGE | mean net gain of the stretches with bitcoin leading, against 0; one side; 5 in 100. Beside, not judged: stretches without its lead |
| REFUTED | the mean is under 0 once the number of stretches given in `tables/frozen_bitcoin.json` is reached |

**Companion line, same signal without the hot state** (not a rule; it says if agitation matters at all): on days that are not hot, bitcoin's lead above 0, a bet of the same kind begun every 5 days from 2022-01-01 on, against those without its lead.

**Known against it when written:** nothing of the kind in 2018-21; 41 stretches; one of 56 readings.
**The days since 2026-09-01 are not read.** They wait until they hold enough stretches, and until the operator allows it: `common/path_to_live.md` keeps them for the final test.
