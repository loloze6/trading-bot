# The reasoning layer's second campaign: the three fixes of the first (2026-12-10)

(Written before it runs, the designer, ~02:45 Paris.)

## Purpose
Read the three fixes made after the first campaign (`REASONING_FIRST_CAMPAIGN_RUN.md`, "Defects"), on a fresh campaign
on the live portfolio: the choose rule (a never-tested hypothesis before a retest), the challenge given the earlier
tests, read_test following a supported cause with a candidate fix (a `change`).

## Settings
Campaign `second_20261210`, `--turns 15`, `--budget 12` USD, model `claude-opus-5-5`; a new diagnosis.

## Expected outcomes (fixed before)
1. **The fixes work:** retests take at most 3 of the 15 turns; no hypothesis is tested more than twice; the judge is
   called at least once (a `change` tested); no step stops the campaign.
2. **Partly:** one or two of those hold.
3. **Not:** none holds; the reading names which fix did not act and why.
Also read: whether a judged change helps (by its band) and what it is; the five findings F1 to F5 of the first card.

## Reading (the designer, 2026-12-10 ~03:15 Paris)
**Outcome 1: the fixes work.** 15 turns, 43 step calls, 5.96 USD (the diagnosis's 0.53 now counted), about 22 minutes;
no stop.
| Expected | Result |
|---|---|
| retests at most 3 of 15 turns | **0**: every turn tested a new hypothesis |
| no hypothesis tested more than twice | met (each once) |
| the judge called at least once | **2 changes judged**: removing 032-01 (does not help: Calmar 2.54 against 2.71 on all years, though 1.56 against 1.52 from 2022) and faster volatility on every strategy (does not help at 13, 20 or 30 days: Calmar 2.36 to 2.44, worst fall up to 23.3 %, as the judge found on 2026-12-09) |
| no stop | met |
Also: 6 of 10 aspects tested; 4 rule proposals (H005, H006, H008, H015), 1 pipeline brief (H014), **1 information
request** (H013: BTC's trend read beside each altcoin, from 2016; the engine runs one coin per strategy).
**Against F1 to F5:** F1 yes (H012 supported: from 2022, 10 of 13 strategies lose in "rising agitated" days and 9 of 13
in "rising calm", all positive before; H001: 12 of 15 lower from 2022 in the rising labels, p 0.035); F2 partly (H004:
7 of 13 long members at or below a random entry in down markets from 2022, one short of its rule; H003: 6+-bar trades
in down windows keep less than random, t -2.25); F3 not reached in 15 turns (018-05 not named); F4 partly (the judge
rejected faster volatility, as on 2026-12-09; keep the gain was not proposed); **F5 yes** (the information request).
**New:** the rising labels since 2022 mark exhausted rises (H012), the same finding as the market regime check of
2026-12-09 (the decay is in the rising days), now on the coin labels and strategy by strategy.
**Still open (for the operator):** the cycle tests one hypothesis per turn, so a fix found helpful on 2026-12-09 (keep
the gain) is reached only if a reading proposes it; and every change proposed so far is judged one at a time.
