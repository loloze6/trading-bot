# judge: the proof's reading (2026-12-10, night build, branch `reasoning-judge`)

What was run: `helper/judge.py` on the six change files of `changes/` (results in `results/`, one per file, not committed by the repository's `.gitignore`; every number used is in the tables below), and
`helper/test_judge.py`. The live file (v8, 24 coins, 15 strategies), 538 USD, accepted fall 40 %, judge part from
2022-01-01. Venv from `trading-bot/requirements.txt` (pandas 2.3.3). The expected outcomes were committed before any
proof ran (`../card.md`, "Done when"; commit `dd03bb1826b`).

## Summary
| # | Proof | Expected | Found | Held |
|---|---|---|---|---|
| P0 | tests | pass, under 10 s | 11 passed in 0.3 s; a leaky fast_vol (no one-day shift) is caught | yes |
| P1 | keep_gain ½ | 2.763 / 1.600, 0.2054, 0.9737, 0.4711 / 0.2731 | 2.763 / 1.600, 0.2054, 0.9737, 0.4711 / 0.2731 | **exact** |
| P4 | keep_gain band ⅓, ½, ⅔ | ⅓: 2.768 / 1.597, 0.2028; ⅔ and verdict: reported | ⅓ exact (and 0.9862, 0.4667 / 0.2679 as the reference); ⅔: 2.815 / 1.631, 0.2033; **helps** (3 of 3) | yes |
| P2 | own_results 60 | 3.123 / 1.753, 0.1703, 1.1744, 0.5217 / 0.2904 | the same | **exact** |
| P3 | own_results band 40, 60, 90 | 90: 2.207 / 1.154, 0.2351; "does not help" | 90 exact; 40 fails too (2.582 / 1.456); **does not help, decided by 40** (the first failing setting) | yes |
| P5 | remove 018-05.b1 | weights = the leave-one-out's; 3.036, 0.1905, 1.0499 | weights identical to `combine.choose` on the 14 (14 of 14); 3.036, 0.1905, 1.0499; **helps** | **exact** |
| P6 | stretch 2 | 2.460 / 1.264, 0.2230, 0.8969, 0.3576 / 0.1859; does not help | the same; does not help (all 3 settings fail) | **exact** |
| P7 | fast_vol 10 | Calmar and factors fall as that session; accepted return different (≈ 0.34) | 2.314 / 1.230, 0.2342, 0.854 (same); accepted 0.3317 / 0.1811 (that session 0.3811 / 0.1642); does not help | yes |
| P8 | add a candidate | runs end to end | runs; does not help (2.484 / 1.350, 0.2327) | runs; no reference |
| T | time | load ≈ 10 s, a setting ≈ 5 s | load 8 s (modify), 27-30 s (add, remove: rule 1's boxes); **one setting 0.3 to 1.5 s** | faster than expected |
Same change file twice: identical result (the run times apart).

## The rows (Calmar all / from 2022, worst fall at the factors, size, return at the accepted fall all / from 2022, share of held strategy-coin-days it acts on)
| Change | Setting | Calmar | Factors fall | Size | Accepted return | Acts | Helps |
|---|---|---|---|---|---|---|---|
| none | | 2.711 / 1.521 | 21.38 % | 0.9355 | 46.7 / 26.2 % | | |
| keep_gain | ⅓ | 2.768 / 1.597 | 20.28 % | 0.9862 | 46.7 / 26.8 % | 18.1 % | yes |
| | **½** | 2.763 / 1.600 | 20.54 % | 0.9737 | 47.1 / 27.3 % | 13.8 % | yes |
| | ⅔ | 2.815 / 1.631 | 20.33 % | 0.9838 | 48.4 / 27.8 % | 10.6 % | yes |
| own_results | 40 | 2.582 / 1.456 | 19.28 % | 1.0373 | 43.4 / 24.3 % | 41.2 % | no |
| | **60** | 3.123 / 1.753 | 17.03 % | 1.1744 | 52.2 / 29.0 % | 39.8 % | yes |
| | 90 | 2.207 / 1.154 | 23.51 % | 0.8507 | 35.6 / 18.4 % | 35.5 % | no |
| stretch | 1.33 | 2.084 / 1.090 | 22.91 % | 0.8730 | 26.3 / 14.0 % | 32.3 % | no |
| | **2** | 2.460 / 1.264 | 22.30 % | 0.8969 | 35.8 / 18.6 % | 12.6 % | no |
| | 3 | 2.631 / 1.456 | 21.20 % | 0.9434 | 44.8 / 24.7 % | 1.4 % | no |
| fast_vol | 7 | 2.325 / 1.250 | 22.98 % | 0.8703 | 31.9 / 17.4 % | 41.2 % | no |
| | **10** | 2.314 / 1.230 | 23.42 % | 0.8540 | 33.2 / 18.1 % | 43.0 % | no |
| | 15 | 2.440 / 1.336 | 22.89 % | 0.8737 | 35.6 / 19.7 % | 45.5 % | no |
| remove 018-05.b1 | | 3.036 / 1.791 | 19.05 % | 1.0499 | 49.0 / 28.5 % | 16.6 % | yes |
| add 030-03.b1.b1.d2.g1 | | 2.484 / 1.350 | 23.27 % | 0.8595 | 40.0 / 22.3 % | 5.9 % | no |

**Verdicts: 2 changes help (keep_gain, remove 018-05.b1), 4 do not (own_results, stretch, fast_vol, the candidate).**
own_results is the case the judge was built for: 60 alone looks like the best change of the night (+15 % Calmar), and
both its neighbours fail; the band says a fit, as `runs/OWN_RESULTS_WINDOW_CURVE_RUN.md` concluded by hand.
keep_gain helps at all three settings; ⅔ (acting on fewer days) is the best of the three, which no one had measured.

## P7: why fast_vol's return at the accepted fall differs from that session's
The Calmar (2.314 / 1.230) and the worst fall at the factors (23.42 %) are the same: both read the file's multipliers,
and both measure the factors fall with the same function (`sizing.factors` on the common records). Only the return at
the accepted fall differs, because the frames differ:
| | That session (`runs/PROTECT_FAST_VOL_RUN.md`) | The judge (`change.md`'s frame) |
|---|---|---|
| coin and correlation factors | measured again on the scaled records: mean coin factor 1.25 → 1.51 (the smaller positions are scaled back up per coin) | the file's, kept |
| costs | the engine's (no measured costs, no unit rounding) | measured costs, units rounded |
| baseline in that frame | 42.7 % / 19.6 % | 46.7 % / 26.2 % |
| fast_vol 10 | 38.1 % / 16.4 % (-4.6 / -3.2 points) | 33.2 % / 18.1 % (-13.5 / -8.1 points) |
Both say the same: fast_vol lowers the return at the accepted fall. The judge's loss is larger because the factor's
smaller positions are not brought back up by the coin factors. See the card's Open 6: which frame the judge should use
is a definition question for the operator.

## Run time (the cycle will call the judge many times)
Loading the book: 8 s; with add or remove, 27 to 30 s (rule 1's boxes, `update.cells`, read the 15 or 16 common
records). One setting: 0.3 to 1.5 s (keep_gain's state loop is the slowest). A whole modify judgement (none + 3
settings): 9 to 12 s; add or remove: 28 to 31 s.

## Untested
- `add` against a reference: none exists. The candidate trades on its 19 common-record coins only (`candidate_coins`);
  it has no record on LINK, SHIB, SOL, UNI, XLM (the final-test coins), where it does not trade.
- A portfolio other than the live file (the `portfolio` field is passed to `Book`, not exercised).
- `strategies` other than `"all"` for modify on the real book (tested on the toy book only).
- Combining modifiers (not built; Open 2).

## The criterion changed (2026-12-10, the operator: "Yes, go")
The judge now decides on the return at the accepted fall alone (higher on all years and from 2022, at every setting);
the Calmar and the worst fall at the factors are shown, not tested. The six changes above and the second campaign's
two (`../second_20261210_run/`, H009 and H016, kept as written under the old rule) were run again: **every number is
identical; only the verdicts below move.**
| Change | Return at the accepted fall, all years / from 2022 (none: 0.4672 / 0.2624) | Old verdict | New verdict |
|---|---|---|---|
| keep_gain | ⅓: **0.4667** / 0.2679; ½: 0.4711 / 0.2731; ⅔: 0.4842 / 0.2781 | helps | **does not help** (⅓, all years, by 0.0005) |
| remove 032-01 (H009) | **0.4676** / 0.2858 | does not help | **helps** (all years by 0.0004) |
| remove 018-05.b1 | 0.4896 / 0.2848 | helps | helps |
| own_results, stretch, fast_vol, the candidate, H016 | lower at a setting at least | does not help | does not help |
Both moves are by less than 0.1 point a year.

**The threshold band brought in line with `change.md`** (2026-12-10): ± a quarter of a standard deviation (2: 1.75, 2,
2.25), no longer ⅔ and 3⁄2 (1.33, 2, 3). stretch again: 1.75: 0.2945 / 0.1533; 2: 0.3576 / 0.1859; 2.25: 0.4006 /
0.2104 (none 0.4672 / 0.2624): **does not help**, as before.

## The frame changed (2026-12-10, the operator: "fix the judge's frame")
Each portfolio is now sized as a version with its weights would be (coin factors, correlation factor and size measured
again, `Book.version_factors`; `change.md`, "the frame"); today's weights give the live figures (46.72 % / 26.24 %, a
test). The 8 changes again (return at the accepted fall, all years / from 2022; none 46.72 / 26.24 %):
| Change | Settings | Old frame | **New frame** |
|---|---|---|---|
| keep_gain | ⅓ 49.67 / 28.88; ½ 49.46 / 28.64; ⅔ 50.11 / 29.04 | does not help (⅓ by 0.05 point) | **helps** (every setting, Calmar 2.85-2.89 against 2.71) |
| remove 018-05.b1 | 54.77 / 31.95 (Calmar 3.23 / 1.88) | helps | **helps** (by more) |
| remove 032-01 (H009) | 43.54 / 27.00 | helps (by 0.04 point) | **does not help** |
| own_results | 40: 48.48 / 26.75; 60: 58.39 / 32.04; 90: 39.84 / 21.06 | does not help | does not help (90) |
| fast_vol, stretch, the candidate, H016 | all lower | does not help | does not help |
The old frame understated the changes that lower positions (keep_gain, the removals of a large position) and overstated
those that raise them. The box changes E1 and E2 (`runs/BOX_PEERS_CALMAR_RUN.md`) were judged in the old frame; the
exposure cap was measured in the new one (`runs/STRATEGY_TRAITS_RUN.md`, "re-sized as real versions").

## The judge reuses the portfolio creation's code (2026-12-11, branch `judge_reuses_creation_code`)
Why: the operator (2026-12-10): "I would have expected the judge is reusing the portfolio creation rule existing - the
bug is created because we duplicated the logic?". Two copies are removed: rule 5 (`judge.rule5` copied the last lines
of `combine.choose`) and the worst fall at given factors (`Book.at_factors`'s inner `factors_fall` re-measured what
`sizing.factors` measures; `Book.factors_fall` repeated `Book.version_factors`). Behaviour must not change.

Expected (written before the change ran; the proof: `reuse_proof.py`, run before and after, outputs compared file by file):
| # | Fixed input | Expected after the change |
|---|---|---|
| R1 | the judge on the six change files of `changes/` (P1 to P8; the run times apart) | identical results, every row and verdict |
| R2 | `combine.choose` on v21's candidates (its `boxes.csv`, the register's rows, `update`'s `related`) | identical weights, boxes, crowds and log |
| R3 | `sizing.factors` on v21 (`sizing.for_version`, commit and time apart) | identical |
| R4 | the live Book: `version_factors`, `factors_fall` (all years, from 2022, with the 15 weights and with one left out) and `at_factors(...).factors_fall` at the file's factors and at v21's sizing factors | identical numbers |
| R5 | the replay's `step5.weights_after` (018-05.b1 leaving) | identical weights |
| R6 | the cards' tests (`pytest -q strategy_designer_v2/steps_cards`) | the same counts as before (pass and fail) |
Not run: the judge's `add` of night20261210_c2b_run 122-02.d1: its records are not on this branch.

Found (2026-12-11; `reuse_proof.py` before the change, on commit 47041693b7e, and after it; venv from
`trading-bot/requirements.txt`): **the 10 output files are identical** (`diff -r`: no difference): R1 the six judge
results (verdicts 2 helps / 4 do not, every row as the table above; `rule5_check` true for add and remove), R2 `choose`
on v21 (17 weights, 125 log lines), R3 `sizing.factors` on v21 (worst fall 0.1696, correlation factor 1.6149), R4 the
Book's 24 numbers (factors fall 0.2138 all years / 0.2291 from 2022; at_factors at the file's and at the measured
factors), R5 `weights_after` (14 weights). R6: the cards' tests 584 passed, 2 skipped, before and after. **Held.**
Where each rule lives now: rule 5 in `combine.rule5` (on `combine.boxes_of`), called by `choose`, `judge.rule5` (which
only picks the keys) and so the replay's `step5`; the worst fall at given factors in `sizing.fall_at_factors` (with
`combined`, `at_coin_factors`, `worst_fall`, which `sizing.factors` itself uses), called by `Book.at_factors`;
`Book.factors_fall` is `Book.version_factors`'s fall (both read `Book.common_records`).
