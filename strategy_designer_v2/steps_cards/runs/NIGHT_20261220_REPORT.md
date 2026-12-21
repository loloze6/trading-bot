# The night of 20 to 21 December, in plain words

Written 2026-12-21 about 08:30 Paris. Times are Paris time. The detail of every step is in the records named below and
in `NIGHT_20261218_RUN.md` (journal), `topics/NEXT_STEPS.md` (the table, up to date).

## In brief
- All the night of 18 December's work and the five builds we agreed are in the working branch, and **master now holds
  them** (your "E31 go"). Every merge was tested at the merged state: bot 2,035 passed, 0 failed; cards 574 passed,
  0 failed after the clean-up.
- **The new portfolio rule is in force; v27 is built** (37 strategies). Its honest figure: +67.6 % a year at a 20 %
  fall against +39.4 % for today's rules; the clean figure (without strategies chosen on all years) +54.5 % against
  +38.4 %.
- **v27's final test on fresh dates ran but is incomplete**: the price files stop on 17 November, so a third of v27 was
  left out. The rule that allowed it is fixed; the data can be filled exactly. Your choice below.
- **Both research runs you picked finished**: their claims were finally tested, and neither pays.
- **Six defects were found by the runs and fixed**, and two new questions for you (topics 80 and 81).
- About 51 USD spent on the two runs.

## 1. The merges ("go, start the merges in that order")
| Order | What came in | Tests at the merged state |
|---|---|---|
| 1 and 2 | session A: the new rule, the honest judge, two figures per version, the final test of several versions; with it session E's work, the speed fix and the v8 direction run | bot 1,853 passed, 0 failed |
| 3 | sessions B and C: the market layer on raw candles, the data mechanism, the engine's fixes | bot 1,971 passed, 0 failed |
| 4 | session E | already in with 1 |

## 2. The five builds agreed in our discussion ("plus the dev related to design agreed")
| Build | What it changes, in business terms | Proof |
|---|---|---|
| **The P3 check counts both legs of a flip** (B) | When a strategy turns from long to short, the bot closes then opens; the check counted only the opening's cost. Now it counts both: the account was right, the check was short | the failing mock passes (+0.82 % to +0.025 %); plain v8 and the live v8's rehearsal still pass |
| **"No value, never 0"** (C, topic 77) | A calculation without its history gives no value: the strategy does not trade on that bar, and the bar is counted. Before, it gave 0, a false value it acted on | same files for v8 and 10 random plans; one old strategy changes, held by no portfolio |
| **D6: any frequency** (C) | A value published once a day, week or period is read from the moment it is published and kept until the next; an hourly strategy can now read a daily series | 30 of 30 checks that no value is read early; same files for every data strategy |
| **Option B for v8's 5 tests** (E) | The tests compare the code with the exact record the live file was made on; the live file is never touched | 5 of 5 pass |
| **Packing new records** (E) | Each new backtest record keeps its ~1,250 small files in one compressed file; nothing is lost | the same bytes unpacked; every reader reads both |
| **The data cards** (D) | One card per business information, 35 in all: 21 usable for research now, 9 not yet, 5 no | each element measured or marked "not measured" |
| **The next version, v27** (A) | The rule in force is now "distinct bets" (today's kept by name); the night's three paying runs added; v27 built | its two figures above |

## 3. Your decisions of this morning
| Line | What was done |
|---|---|
| E31, master | master moved forward to the working branch (after taking the live session's own commits in first) |
| A41, two runs, 25 USD each | coins moving together and funding, both resumed on today's code (results in section 5) |
| E33, repack the old files | parked |
| E34, the component builder's trap | a component's code now ends at the first line that is not its own: a rebuild can no longer delete a helper below it (208 components checked, 170 past builds re-applied: 0 differ) |
| E35, the loop after a refused call | it asks for the components once more; refused again, it stops and names the cause; it cannot spin (91 finished runs replayed: 0 decisions changed) |
| E36, the clean-up | the documents say only what is true today; 12 old reasoning folders removed; 574 cards' tests pass |
| The live machine's update | given to the live session with its objective and tests (your go of this morning) |

## 4. The fresh-dates test of v27
**What it is:** the last check before a version can trade. v27 (new rule) and v24 (today's rules) run on dates never
used to choose anything: from 1 September 2026 to the last day we have.

**What happened:** the test window ran to 26 November, the last day of the daily price files. But the hourly and 4-hour
files stop on 17 November, so every strategy on those bars was silently left out: 11 of v27's 37 (a third of its
weight). On the daily strategies alone (86 days), the two cannot be told apart: v27 +1.2 % (worst fall 0.6 %), v24
+3.3 % (2.0 %), while simply holding the coins lost 12.1 %.

**What was fixed:** the window now ends on the last day every file covers, and a strategy without data stops the test
and is named, never silently skipped.

**The data can be filled exactly:** the hourly files are built from Kraken's own trade history. Rebuilding 3 days that
we already have gave 72 of 72 hours identical, on BTC and on the thin coin ZEC. Filling 18 November to 20 December for
the 25 coins: about 15,000 calls, 6 to 7 hours; the daily files fill in a minute.

## 5. The two research runs
| Run | Claim | What was tested | Result |
|---|---|---|---|
| Coins moving together (30.33 USD) | when most coins rise or fall together, a coin's next move follows or reverses | 16 ideas, including the 4 core ones (unblocked by the night's fixes) | all "no effect"; 0 paying: broad 5-day moves neither revert nor continue |
| Funding (31.20 USD) | funding high or low against its own past predicts the next move | 3 ideas on that claim (unblocked by the harness fix), 10 in all | all "no effect" on the claim; 0 real and paying; funding exhausted as a theme |

## 6. Defects found by the runs, and fixed
| Found by | The defect | The fix |
|---|---|---|
| the market runs | one older test broken by a late change made every new component fail | the test fixed; the refused components asked again |
| the lending-rate run | the engine gave a veto too little history: it read 0 on every bar | the engine fixed; then topic 77 |
| the funding run | the component check demanded a value even on days the input file has a gap | a value is required only where the inputs have one |
| the clean-up | two tools (what a run adds; the reasoning judge) still built portfolios by the old rule | every tool uses the rule in force or the version's own rule |
| the fresh-dates test | a strategy without data was silently left out | the window rule; a missing strategy stops the test |
| the leaders run | the loop stopped "no idea left" after a refused call | E35 |

## 7. What waits for you, explained
**a) The fresh-dates test of v27 (my recommendation: fill first).** Fill the price data (6 to 7 hours, exact, from
Kraken's trade history), then run both versions on about 111 days (1 September to 20 December). Or run now to
17 November (77 days). Filling gives 34 more days that nobody has read, and our research price files are a month out
of date anyway: every future run gains from it.

**b) Topic 80, the live machine's nightly check.** Every night the live machine replays the day's finished session with
today's code and requires identical files. When new code adds a column to the records (as the code of 14 December did:
"the position after the holding period"), a session written by the old code lacks it, and the check raises a false
"broken". A (my recommendation): replay each old session with the code version that wrote it (stored in the session's
own file), byte for byte, so the check stays exact. B: compare old sessions only on the columns both have: simpler,
but a change in a column left out would go unseen.

**c) Topic 81, a measure that has no meaning on a real day.** Example: the share of a coin's futures trades that were
buys. On a day nobody traded ALGO's perpetual (3 September 2022), the share is 0 divided by 0. Three components hit
this on rare days. A (my recommendation): no value, so the strategy does not trade on that bar and the bar is counted:
the same rule as "no value, never 0". B: a chosen value (0, or the day before's): a guess the strategy would act on.

**d) E37, step 7 sees only 22 coins.** Step 7 reads a strategy's results and proposes the next ideas; it can propose to
test an idea on more coins. It takes its list of coins from a card's wording, which names 22, while 66 coins have data.
The fix: read the list from the data itself. Small, one rule.

**e) E38, step 3 is not told that the other coins can be read.** Steps 1 and 2 (the brief and the ideas) and the
component builder learn "a strategy can read the other coins of its list" from the data card; step 3, which writes the
test plan, still has its own older wording. Risk: a market idea refused or planned wrongly at step 3. The fix: the same
derivation in step 3. Small, one rule.

**f) Already noted: the GitHub security alert.** It is on GitHub's Security tab, Dependabot alert 1. The Claude SDK
is no longer in any requirements file on master; only you can open the alert page and see which package it names now.
