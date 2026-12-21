# Step card: the direction (folder `direction/`)

Status: **2026-12-16, the operator: the how and the theme merged into one step** ("Yes please"; the how and the theme
said the same thing for two readers). Built and unit-tested the same day (section 6). It replaces the earlier `../how/`,
`../theme/` and `../box/` (the box was absorbed by the why's "on which coins" level).
The step before is the need (`../need/card.md`); after it: the research run (`run_brief --need C`, the command this step
writes), then the judge (`../check/`), on every idea that run backtests.

## 1. Objective
**What must a new strategy do to reduce the need's metric, and where?** One source: the requirements with
their checks, and the same requirements in words (read by the research run). The judge (`../check/`) does not read
this step's files: it checks the need's metric (see Open).

## 2. Input
`why/<campaign>_run/chain.json`, `need/<campaign>_run/need.json` (the metric, its split by part and by the coins the
why named).

## 3. Output
`direction/<campaign>_run/direction.json`, `direction.md` (requirements, where, open, the words), `research.txt` (the
words alone), `command.md` (the research run's command, with `--need C`).

## 4. Rules
| # | Rule | Why |
|---|---|---|
| 1 | One requirement per measured part of the need's split: the side held, then each kind of part (signals, holding periods, trade gate), ordered by the loss it carries; each turns its measured "because" the other way | the how's rule of 2026-12-16 (the operator's review, point 1) |
| 2 | Each requirement is checked by the need's metric on its part (total, and on the coins named) | one metric from the need to the judge |
| 3 | Where: the coins the why named; the parts are read on the first of them (the coins the why's next levels read); none named: all coins | the "on which coins" level |
| 4 | A property the why did not measure is "open"; a part adding no loss asks nothing | nothing guessed, nothing filtered |
| 5 | The words are an aggregation of the requirements: no wording of their own, no list of components | the operator's review, point 3 |
| 6 | No box by default: the coins named, market type included, are in the words | the operator's review, point 2 (the box never proved useful) |

## 5. Logic (`helper/direction.py`)
`where`, `build`, `words`, `markdown`, `command`, `run`. Tests: `helper/test_direction.py` (4).

## 6. First run and unit test (2026-12-16, v8 with the "on which coins" level, `v8coins_run/`)
**Where:** coins moving on their own, coins in rising agitated markets and more volatile coins. The need's metric on
them (worst falls, the groups overlap): -49.7 of the -73.0 points on coins moving on their own (68 %), -5.1 in rising
agitated markets (7 %), -15.0 on more volatile coins (21 %).
| Part | Because | So the new strategy | Checked by |
|---|---|---|---|
| the side held | long when the market falls (-73.0 in the worst falls, -49.7 on coins moving on their own) | its side earns in those falls, on those coins: a position that gains then | its side's points there above 0 |
| signals | -35.2 on coins moving on their own | its signal's position does not lose in those falls (which property: open) | at least 0 |
| holding periods | -14.8 on those coins | it does not keep a position after its signal has faded | at least 0 |
| trade gate | +0.3: no loss | no requirement | none |
**Against the night's theme** (`../theme/v8_run/rising-calm-long.theme.txt`): no box (the night: rising calm, long and
short); where = the coins the why measured; no list of held components; the requirements and their checks are the
words, not a paraphrase.
**On the night's finds** (full records, equal weight over coins, v8's worst-fall days): 133-01.e1 loses -8.1 on coins
moving on their own (-21.0 in all), 133-02.e2.e2 -19.1 (-30.3): both fail the first requirement there, as the change judge
(`../judge/`) says they do not help.

## 7. Open
- Open (found 2026-12-18, not decided): rule 2 and the column "Checked by" (the output titles its table
  "Requirements (read by the judge)") say each requirement is checked; the judge (`../check/helper/check.py`) never
  reads `direction.json`. It checks one quantity, the idea's side points in the portfolio's worst falls (total and on
  each coin group named). The signal and holding-period requirements are checked by nothing: an idea's record holds
  its position only.
