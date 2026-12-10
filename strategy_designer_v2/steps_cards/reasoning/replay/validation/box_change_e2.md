# Change E2: in each box, a strategy earns per day held at least what holding the coin earns there

(The run `../../../runs/BOX_PEERS_CALMAR_RUN.md`, change E2, the operator's reference. Part `admission`
(`../helper/parts/admission.py`, setting `{"added_bar": "box_holding_gain", "before": "2022-01-01"}`, with the
spec's `"inputs": "built from"`), tests `../helper/test_admission.py`. Written 2026-12-10, before any run; the findings are added below.)

## The bar, in plain words
In each of its boxes (rule 1's boxes, unchanged), a strategy's **return per day held** there must be at least what
**holding the coin** earns per day in that box. Below it in any one box: not admitted (as rule 2 does for a losing
box). Then rules 1 to 5 run unchanged (`update.select`).

## How holding is measured (so that the comparison is fair)
The strategy's side is combine's own "return in a box" (`boxes.read_book`): on its common record, one row per coin
and day (the day's last bar), the regime at that close, the position held at that close earns the next day's return
of the value. Holding is read **on the same rows of the same record**:
- **the days:** every coin-day of the record whose regime at the close is the box's regime, whether the strategy holds
  a position or not ("buy when the coin enters the regime, hold while it stays"), on the same coins and windows;
- **the return:** the coin's close at the next row over its close at this row (the record's own closes, the same bars
  as the value), so the same next day, the same window edges (a window's last day has no next day for either);
- **the side:** long: holding's return; short: minus it (being short the coin all the box's days);
- **the days read:** rows whose next day is before 2022-01-01 (`chosen_on` 2016-2021): no return of the judge part is
  read. The boxes themselves are rule 1's, as today (read on the whole record: that is today's rule, unchanged).
- A box with no day held before 2022 is not read; a strategy with no box read keeps today's decision (counted apart).
- Proof that the strategy's side is combine's measure: `test_the_bars_return_in_a_box_is_combines` (on every day, the
  bar's return in each box equals `boxes.read_book`'s, to 1e-12).

**Shown, not ruled:** holding on the strategy's own days held in the box, its mean position there, and the t of the
difference. Why: a strategy holds 0.3 to 0.7 of its capital (the run card), so its return per day held is about half
the coin's move; against a full position held every day it can fail by its size, not by its choice. These columns say
which.

## The inputs and the base
The 122 candidates of v8 ("built from"). Today's rules on them give 16 strategies, not the live file's 15
(`admission.md`, E0: rule 2 changed after v8 was built). The spec's `"inputs": "built from"` (one spelling with E1's, since the merge) forces these inputs and gives
the frame today's rules on them as the base (`today`), as `common/replay.md` asks ("compared with its own rule at
today's setting ... never with a portfolio made under other rules").

## Expected outcomes (written before the run)
| # | Expected | Why |
|---|---|---|
| C (run card) | E2 changes little: at most 2 of today's 16 leave | the run card's rough check: 018-05 beats holding in its 4 boxes |
| E2a | **I expect the opposite of C:** the bar bites widely: at least 30 of the 122 fail one box, and at least 4 of today's 16 leave; the failures sit in boxes where holding earns (long in a rising regime, short in a falling one) | the strategies hold 0.3 to 0.7 of a position; holding is a full position every day of the regime; in a regime that moves the coin's way, a half position earns about half |
| E2b | in failing boxes, holding on the strategy's own days held is close to holding on all the box's days, and the return divided by the mean position is close to or above holding: the bar measures the size more than the choice | same reason |
| E2c | 018-05.b1 passes (the run card's check) | its boxes include falling regimes where holding loses |
| E2d | in boxes of a falling regime on the long side (and rising on the short side), the bar is below 0 and every strategy passes it | holding loses there; a strategy admitted by rule 2 (not shown to lose) is above it nearly always |
| E2e | the judge (from 2022, return at the accepted fall): I do not know. If the leavers are long strategies of rising boxes, the 2022 fall may favour the changed portfolio | |
| E2f | step 11's measures (`update.measure`) for today's and the changed portfolio: the changed one's Sharpe lower than today's on all years if it loses strategies (fewer strategies, less spread) | |
| E2g | the same spec twice gives the same file (but `seconds`) | |

## Found (2026-12-10; `box_change_e2/`: `e2.json` the spec, `e2.result.json` the frame's result, `e2_periods.json`
the three periods, `e2_all_years.result.json` and `e2_measures.json` from `describe.py`)

### Against the expected outcomes
| # | Expected | Found | Held? |
|---|---|---|---|
| base | today's rules on the 122 give 16 | 16 (the live 15 + 028-04.b1), as `admission.md` E0 | yes |
| C (run card) | at most 2 of the 16 leave | **9 of 16 leave**, 3 enter (were out by rule 4, related to a leaver): 10 held | **no** |
| E2a | ≥ 30 of 122 fail; ≥ 4 of 16 leave; failures where holding earns | **90 of 122 fail** (93 out by the bar, counting 3 whose short name repeats); 153 of 448 boxes read fail: rising agitated long 80 of 93, falling agitated long 39 of 46, choppy calm long 18 of 87, falling calm long 8 of 83, rising calm long 5 of 92; short boxes 1 of 41 | yes |
| E2b | the bar measures size more than choice | of the 153 failing boxes, **118 pass** when the return is divided by the mean position held; on its own days held, holding earns more than the strategy in 143 of 153 (the strategies pick days where the coin rises well above the box's average, but hold 0.2 to 0.8 of a position); **17 of 153** are shown below (t of the difference ≤ -2) | yes |
| E2c | 018-05.b1 passes | **fails** on 2016-2021: rising agitated long 27.0 bp against holding's 46.9 (t -1.2), falling calm long 3.2 against 6.8. On all years it fails by 0.4 bp (rising calm long 9.0 against 9.4); the run card's rough check passed it in all 4 boxes | **no** |
| E2d | falling-long and rising-short boxes: bar below 0, all pass | half true: on the short side every box but one passes (holding's bar is -8 to -54 bp). On the long side, **a falling regime is not a losing one for holding** on 2016-2021: falling agitated long +50.9 bp a day (median), falling calm long +7.7 | **no** (long side) |
| E2e | the judge: I did not know | **`helps`** (below); but see "what the verdict rests on" | answered |
| E2f | the changed portfolio's Sharpe lower | judge frame: lower (all years 2.14 against 2.20; from 2022 1.31 against 1.44). Step 11's measure (`update.measure`, common records, no multipliers): higher (2.06 against 2.01) | half |
| E2g | the same spec twice: the same file | identical but `seconds` | yes |

### Who leaves, who enters, who is reweighted (chosen on 2016-2021)
- **Leave (9):** 001-01.a1.c1, 018-05.b1, 028-04.b1, 030-03.b1.b2.d1, 011-01.b2.b2.b1.d3.b1, 031-01.g1,
  031-01.g1.g1.g2.g1.d1, 031-01.g1.g1.g1.g3, 092-01.e1.e1.e1 (each fails one or two long boxes, mostly rising or
  falling agitated; only 028-04.b1 is shown below holding, t -2.8 in falling agitated long).
- **Enter (3):** 018-02, 031-01.g1.g1.g2.g1.d2, 031-01.g1.d1 (today out by rule 4, related to a leaver).
- **Reweighted:** 077-01.b1 0.333 → **1.0** (alone in choppy agitated long), 011-01.b2.b1.d1 and 026-03.d3.d1.d1
  0.091 → 0.167, 032-01 0.091 → 0.167, 067-02.b1.b1.d3 0.1 → 0.2; 026-04 and 074-01 stay at 0.2.

### The numbers (the judge's frame; `e2_periods.json`, the 2016-2021 column added on the designer's ask after the run)
| | today's rules (16) | E2 (10) |
|---|---|---|
| return at the accepted fall, 2016-2021 | 57.4 % | **75.2 %** |
| return at the accepted fall, from 2022 | 22.4 % | **23.9 %** |
| return at the accepted fall, all years | 41.0 % | **50.5 %** |
| Calmar 2016-2021 / from 2022 / all | 5.39 / 1.38 / 2.58 | 5.24 / 1.32 / 2.75 |
| worst fall 2016-2021 / from 2022 / all | 11.8 % / 17.5 % / 17.5 % | 11.6 % / 15.1 % / 15.1 % |
| Sharpe 2016-2021 / from 2022 / all | 2.71 / 1.44 / 2.20 | 2.68 / 1.31 / 2.14 |
| yearly return (unscaled) 2016-2021 / from 2022 / all | 63.7 % / 24.1 % / 45.0 % | 60.7 % / 19.9 % / 41.4 % |
| size (from the all-years fall) | 0.865 | 1.113 |
| step 11 (`update.measure`, common records): Sharpe / Calmar / yearly at a 20 % fall | 2.01 / 2.50 / 57.8 % | 2.06 / 2.94 / 70.8 % |

Bar read on all years (a description, `e2_all_years.result.json`): 63 of 122 fail; the same 9 leave but 030-03.b1.b2.d1
and 031-01.g1 stay and 026-03.d3.d1.d1 and 026-04.b2.d1.d2.d2 leave; return at the accepted fall 50.9 % all years,
23.5 % from 2022. (Its `left` and `entered` both name 001-01.a1.c1: two books share that short name, paying_rerun_run's
leaves and retest_1h_run's enters.)

### What the verdict rests on
**`helps` comes from the size, not from a better portfolio per unit of risk.** On every period the changed portfolio
earns less unscaled (from 2022: 19.9 % against 24.1 %) and its Sharpe is lower; its Calmar is lower on 2016-2021 and
from 2022, higher on all years only. What moves is the **worst fall from 2022** (15.1 % against 17.5 %): the frame sizes
on the all-years fall, so the 10 books run at 1.113 against 0.865, and the scaled return comes out higher. On its own
period (2016-2021) the rule does not raise the Calmar (5.24 against 5.39): it does **not** do what the run card's
mechanism asks (remove what lowers the Calmar). One concentration also carries risk: 077-01.b1 goes to a full weight.

### What I would change in the proposal
1. **Compare per unit of position, or on the strategy's own days.** The bar as written compares a part position (0.2
   to 0.8) with a full position every day of the regime: 118 of the 153 failing boxes pass once the return is divided
   by the mean position. Per unit of position, 31 of 122 fail and 6 of today's 16 leave (092-01, 028-04.b1,
   031-01.g1.g1.g2.g1.d1, 031-01.g1, 018-05.b1, 011-01.b2.b2.b1.d3.b1): a measure of choice, not of size. Not run
   through the frame.
2. **Say "below" on evidence, as rule 2 does** (t of the difference ≤ -2): 16 of 122 fail, 1 of today's 16 leaves
   (028-04.b1). The bar as written moves books on noise (e.g. 031-01.g1.g1.g1.g3 fails by 4.3 bp, t -0.3).
3. **Holding is not a bar on the short side or on "falling" long boxes in 2016-2021**: holding earned +51 bp a day in
   falling agitated (rebounds in a rising market), so a long book in a falling box faces a high bar, and short books
   face none. The bar reads the market of 2016-2021 as much as the strategy.

Tests: `helper/test_admission.py` 11 (3 new: the bar on small inputs, its return equals `boxes.read_book`'s, the spec
taken); `reasoning/replay` 41 passed.
