# Direction 4: patterns and popular trading beliefs (started 2026-12-24)
**Purpose:** find whether a figure or a belief many traders act on (or its opposite) pays after costs, and is unlike what the bot holds.
**State:** rules, bar and tests committed; no result read yet.

- Rules, scales, bar, answers, what is expected: header of `beliefs.py` (34 beliefs, 78 with their scales, each read both ways = 156 variants). Machine-found shapes: header of `shapes.py` (9 variants).
- **165 variants: the bar is t 3.6** (brief: up to 300).
- Tests, on made-up prices: cutting later bars changes no earlier signal (78 of 78; shapes and their decisions too); random prices give the machine nothing, a planted pattern is found.
- Left out because tested daily by the campaign: support/resistance, 20-day breakouts, golden cross, squeeze breaks, doji after a run (they are read here at 1 h and 4 h only).
