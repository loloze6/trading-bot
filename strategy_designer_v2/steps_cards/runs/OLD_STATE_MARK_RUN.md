# OLD_STATE_MARK: the plans made under the old state say so

Date: 2026-12-02 (operator: "modify old state regime name by amending it with (old state)"; then "Replay do not need to
mention standard"; "Go"). Next steps A21. No model call, no backtest; nothing moved or removed.

## Purpose
A stored result whose plan names a regime ("falling agitated") was made under the market profile's state, which
changed every 3 to 4 days; the same words now mean the stable regime. Read beside today's results, it misled (the
designer included, 2026-12-01). The operator chose to mark them rather than move or remove them.

## Expected outcomes (written before the proof)
| # | Outcome | Shown by |
|---|---|---|
| M1 | Every plan of the 479 carries the line; nothing else in any plan changes | 479 files, one line added each; a second run marks 0 |
| M2 | No tool's output changes | cards' tests pass; v7 recomputed from the register gives the same books and weights; v7's analysis rerun gives byte-identical files |

## What was done
- The standard field of the regime's contract (`regime-method:`, the plan's header) carries the mark, rather than the
  regime's name in free text (some tools read the `Regime:` line). The line:
  `regime-method: old-state (the market profile's changing state, before 2026-11-30)`.
- `common/regime.py`: the retired name (`OLD_STATE`, `RETIRED`); `declared_method` reads such a line as the method in
  force for the coin's regime (the line says how the strategy was confined, not how the coin's regime is read). Before
  this, an unknown name in that field would have stopped every reader of the plan's method.
- `common/regime.md`: "A plan made under the old state". `common/test_regime.py`: one test.
- `runs/old_state_mark/mark.py`: writes the line before the header's closing `---`; idempotent.

## Reading
**M1 and M2 happened.**
| Proof | Result |
|---|---|
| Plans marked | 479 of 479, one line each; a second run: 0 marked, 479 already declaring |
| Other files changed | `common/regime.py`, `common/regime.md`, `common/test_regime.py`, this run's files |
| Cards' tests (pinned venv) | 294 passed (293 before, plus the new test) |
| v7 recomputed from the register (rules 1 to 5 on the 122 candidates) | the same 19 books and weights |
| v7's analysis rerun (`analyse_portfolio.py v7`) | every file byte-identical (git sees no change) |

## Step back
The misreading is closed where people read (the plan); the tools already decided by the config. Open, not done: the
13 four-hour ideas among the 479 have no new-regime result; space (1.2 GB of old-state records) is a separate, optional
decision (A21).
