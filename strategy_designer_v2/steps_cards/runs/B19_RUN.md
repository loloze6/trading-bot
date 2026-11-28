# B19 (2026-11-28): the mirror test: do the rising-market strategies work on prices turned upside down? (written before the run)

**The operator (2026-11-28):** "if you reverse the graph, the falling becomes a rising (where we found)"; "I give my
go for both" (this test and `B18_RUN.md`), each in its own session. No model call; engine time only.

## Purpose
One question: **is a falling market the mirror of a rising one for our strategies: do the rising-market strategies that
pay still find their effect when every price is turned upside down?** If yes, the falling years hold the same effects
on the short side, and the search has a direct source of short strategies: the mirrors of what already works.

## What the mirror is
Every price p becomes K / p (K one constant per coin). A rise becomes a fall, a bar's high its low, an up day a down
day; volumes stay. The strategies and the bot are not touched; the bot reads each coin's market profile on the turned
prices, so its "rising calm" is our real "falling calm". A long position on turned prices is a short on real ones.

**What reality does not mirror** (so what a failure would point to): real falls are faster than rises and come with
more agitation; bounces inside a fall are sharper than dips inside a rise; prices rose over the ten years.
**One distortion, known before:** on turned prices a real fall of 50 % counts as a gain of 100 %, where a real short
earns 50 %. So the mirror says whether the **effect** exists (step 5); its step 6 is information only. Profit is
measured afterwards on real prices by a real short strategy, for the effects that hold.

## Method (`topics/b19_review/mirror.py`)
- **The sample:** 12 of the 65 rising-market long strategies confirmed and profitable on the 25 coins, drawn once by a
  fixed seed (`sample.json`: 8 daily, 2 four-hour, 2 hourly).
- **The copy:** the bot's code and the 25 portfolio coins' price files, turned, in a folder outside the repository
  (the bot reads prices from its own folder); nothing turned is committed, no shared code is changed.
- **For each strategy:** step 4 on the 25 coins' turned prices; step 5 with its own stored `measure.py` (with the
  direction check) and step 6; then the same on the calmer and the wilder half of the coins (B18's split), since B17
  says the short side lives on the calmer coins.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| R1 | The mirror holds | at least 8 of the 12 confirmed on turned prices | falling markets hold the mirrored effects: build the real short versions and test them on real prices |
| R2 | It holds in part | 3 to 7 confirmed | read which kinds mirror (and on which half of the coins) |
| R3 | It does not hold | 2 or fewer confirmed | a fall is not a rise turned over for these effects; the records say in which profile they break |
Also read: the calmer half against the wilder half (if the mirror holds only on calm coins, B17's finding and the
mirror are one and the same fact).

## Reading
(after the run)
