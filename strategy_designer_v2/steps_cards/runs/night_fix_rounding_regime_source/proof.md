# The proof: the versions rebuilt before and after the fixes

| Version | Files | Identical before/after, byte for byte | Differing |
|---|---|---|---|
| v8 | 8 | 8 | none |
| v10 | 8 | 8 | none |
| v11 | 8 | 8 | none |

Against the stored versions (AFTER; `portfolio.json` and `measures.json` by their fields, the stored files hold the time and commit they were built at):

| Version | File | Same as stored | What differs |
|---|---|---|---|
| v8 | boxes.csv | yes |  |
| v8 | portfolio.json (candidates, rules, books, box_counts, left_out) | yes |  |
| v8 | measures.json | yes | stored only: final_test |
| v8 | analysis/periods.csv | yes |  |
| v8 | analysis/contributions.csv.gz | yes |  |
| v8 | analysis/supply.csv | no |  |
| v8 | analysis/direction.json | no | differs in: kinds |
| v8 | analysis/analysis.md | no |  |
| v10 | boxes.csv | yes |  |
| v10 | portfolio.json (candidates, rules, books, box_counts, left_out) | yes |  |
| v10 | measures.json | yes |  |
| v10 | analysis/periods.csv | yes |  |
| v10 | analysis/contributions.csv.gz | yes |  |
| v10 | analysis/supply.csv | no |  |
| v10 | analysis/direction.json | yes |  |
| v10 | analysis/analysis.md | no |  |
| v11 | boxes.csv | yes |  |
| v11 | portfolio.json (candidates, rules, books, box_counts, left_out) | yes |  |
| v11 | measures.json | yes |  |
| v11 | analysis/periods.csv | yes |  |
| v11 | analysis/contributions.csv.gz | yes |  |
| v11 | analysis/supply.csv | yes |  |
| v11 | analysis/direction.json | yes |  |
| v11 | analysis/analysis.md | yes |  |

The differences against the stored versions, named: v8's `measures.json` lacks only the `final_test` block step 12
added later; v8's and v10's `supply.csv`, `analysis.md` and `direction.json` (`kinds` only: their cells' counts) count
the ideas tried since they were analysed (1,548 and 1,688 then, 1,715 tonight: columns `tried`, `confirmed`, `paying`
only); the twelve boxes' need, supply and score, the box and the ranking: identical. v11: every file identical.
BEFORE: the code at the branch's start (`night-test-entry-day-box`, 48b066d7436), by `runs/night_test_entry_day_box/
rebuild.py`; AFTER: this branch's code with both fixes, by `runs/night_fix_rounding_regime_source/rebuild.py`.
