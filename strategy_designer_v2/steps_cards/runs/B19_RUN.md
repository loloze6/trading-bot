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

## Method (`topics/57_review/b19/mirror.py`)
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
(2026-11-29, about 00:35 Paris; the 12 files of `topics/57_review/b19/turned/`; one session, about 4 h 30, no crash; the
hourly strategies' early windows the engine stops on, as in their stored records on real prices)

**Outcome: R3, the mirror does not hold.** On prices turned upside down, **1 of the 12 strategies is confirmed**, 2 are
unclear, 9 show no effect.

| Kind of effect | Strategy (bar) | t on real prices | t on turned prices | Verdict on turned prices |
|---|---|---|---|---|
| A sharp move against the trend comes back | plunge rebound in uptrends (1h) | 4.08 | **+4.97** | confirmed |
| | deep dips in uptrends rebound (4h) | 3.59 | **+3.20** | unclear (its plan's own second condition) |
| | pullback inside a rising week (4h) | 5.14 | -1.31 | no effect |
| | flat day after a strong rise (1d) | 3.52 | -0.73 | no effect |
| The trend continues | monthly rise, weekly continuation (1h) | 5.90 | +1.83 | unclear |
| | wide day extends an up run (1d) | 3.07 | -0.01 | no effect |
| | high RSI, trend continuation (1d) | 7.70 | -0.46 | no effect |
| | scaled up-week continuation (1d) | 3.63 | -0.72 | no effect |
| | break above the 20-day high continues (1d) | 2.57 | -0.93 | no effect |
| | nearness to the 52-week high (1d) | 4.07 | -1.07 | no effect |
| | weekly momentum in a rising month (1d) | 2.25 | **-2.34** | no effect (reversed) |
| | new closing high continuation (1d) | 2.76 | **-4.89** | no effect (reversed) |

- **"The trend continues" does not turn over: 0 of 8.** A rising coin keeps rising (these 8 are confirmed on real
  prices, t 2.3 to 7.7); a falling coin does not keep falling the same way. Two are even reversed: turned over, "near
  its 28-day closing high, it keeps rising" becomes, on real prices, "near its 28-day closing low in a falling month,
  it **rises**" (t 4.89 in that direction, the strongest number of the table), and the same for a falling week in a
  falling month (2.34). In a fall, weakness is followed by a rebound, not by more weakness.
- **"A sharp move against the trend comes back" turns over in part: 1 confirmed and 1 strong of 4.** A sharp rise
  inside a 30-day fall is given back (t 4.97; 3.20). Night 9's own find (a bounce in a falling market fades, 074) is
  of this kind.
- **Calmer against wilder coins:** no pattern (the confirmed one holds on both halves: 3.03 and 3.71). B17's finding
  and the mirror are not one fact.
- **Step 6 on turned prices** reads "not profitable enough" for all 12: information only, as said before the run.
- Limits: 12 strategies; one sample; the two kinds were named after seeing the first results, not before.

**Step back: what does it show, and what one change would a practitioner make?** The operator's logic was testable and
the test answers: for our strategies a falling market is not a rising market turned over. What a fall holds instead,
by this table, is two things: sharp rises inside it are given back (a short, of the kind night 9 found), and its lows
are followed by rebounds (a long). A practitioner would stop looking for "momentum, short" and test those two, on real
prices, with the workflow: one run each.
