# Box pieces (2026-12-02)
The operator's idea: each strategy cut into one piece per box, the pieces competing under the portfolio's rules,
chosen on 2016-2021 and judged on 2022+. Run file, definitions, reading and step back: `runs/BOX_PIECES_PICTURE_RUN.md`.
- `box_pieces.py`: the script (pinned venv; optional argument: a cache file for the coin-days).
- `results.json`: the measures of the five portfolios on 2022+, the piece counts, the carry from 2016-2021 to 2022+.
- `pieces.csv`: every candidate piece (chosen on 2016-2021): days, share of its strategy's held days, mean return
  before, admitted, kept, weight, mean return on 2022+.
- `windows.csv`: each portfolio's return per window at equal risk (2022+), and holding the coins.
