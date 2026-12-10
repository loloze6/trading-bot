# Change E2: in each box, a strategy earns per day held at least what holding the coin earns there

(The run `../../../runs/BOX_PEERS_CALMAR_RUN.md`, change E2, the operator's reference. Part `admission`
(`../helper/parts/admission.py`, setting `{"added_bar": "box_holding_gain", "before": "2022-01-01", "inputs":
"built_from"}`), tests `../helper/test_admission.py`. Written 2026-12-10, before any run; the findings are added below.)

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
(`admission.md`, E0: rule 2 changed after v8 was built). The part's `inputs: built_from` forces these inputs and gives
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

## Found
(written after the run)
