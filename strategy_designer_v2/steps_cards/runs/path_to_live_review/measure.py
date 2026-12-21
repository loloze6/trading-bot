"""The review's figures on stages 3 and 4 (../PATH_TO_LIVE_REVIEW_RUN.md). Reads finished records after the fact; writes nothing.
From steps_cards, about a minute:

  VENV_PYTHON runs/path_to_live_review/measure.py [V27_LIVE_FILE]

V27_LIVE_FILE: v27's portfolio.json written by trading-bot/live/tools/portfolio_from_research.py in a scratch folder on
the coins of v8_24coins; without it, stage 4 only. Why this cannot leak: past records only; it chooses nothing.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

STEPS = Path(__file__).resolve().parents[2]
for p in ("common", "orchestration/combine/helper"):
    sys.path.insert(0, str(STEPS / p))
import combine as cb  # noqa: E402
import portfolio_book as pb  # noqa: E402
import update as up  # noqa: E402

FRESH = STEPS / "orchestration/combine/final_tests/fresh_dates_2026-09-01_filled"
BLOCK = 20                                             # days drawn together, so that swings stay grouped


def stretches(x, n):
    return (np.exp(np.log1p(x).rolling(n).sum()) - 1).dropna()


def drawn(x, n, rng, times=4000):
    """`times` stretches of n days drawn from x in blocks of BLOCK days."""
    st = rng.integers(0, len(x) - BLOCK, (times, -(-n // BLOCK)))
    return np.stack([x[st + i] for i in range(BLOCK)], -1).reshape(times, -1)[:, :n]


def stage4(rows):
    rng = np.random.default_rng(1)
    for v in ("v8", "v27"):
        w = {b["key"]: b["weight"] for b in json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())["books"]}
        x = cb.portfolio(w, rows, up.COMMON)[0].dropna()
        h = pd.read_csv(up.PORTFOLIOS / v / "honest.daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].dropna()
        h = h * x.reindex(h.index).std() / h.std()     # the same daily swing as the version on the same days
        q = pd.read_csv(FRESH / v / "days.csv", index_col="day", parse_dates=True).portfolio
        print(f"{v}: {len(q)} unused days, {(1 + q).prod() - 1:+.2%}")
        for n in (60, 110, 180, 365):
            for name, own in (("the card's bar (its own record)", x), ("bar on the no-hindsight record", h)):
                bar, r = stretches(own, n).quantile(.1), stretches(h, n)
                z = own.to_numpy()
                gone = (np.prod(1 + drawn(z - z.mean(), n, rng), 1) - 1 < bar).mean()
                late = r[pd.Timestamp("2022-01-01") + pd.Timedelta(days=n - 1):]
                print(f"  {n} days, {name} {bar:+.2%}: rejects {(r < bar).mean():.0%} of the no-hindsight stretches "
                      f"({(late < bar).mean():.0%} from 2022), catches an edge gone {gone:.0%}")


def stage3(live):
    book = {v: pb.Book(538.0, f) for v, f in (("v8", pb.LIVE), ("v27", live))}
    for v, b in book.items():
        n = b.R.notna().groupby(b.coin).any().reindex(index=b.coins, columns=list(b.weights)).fillna(False).astype(bool)
        five = ["XLM", "SOL", "UNI", "LINK", "SHIB"]
        print(f"{v}: {int((~n).sum().sum())} of {n.size} pairs missing, {int((~n.loc[five]).sum().sum())} on {five}")
    d = np.log1p(pd.concat([b.daily().rename(v) for v, b in book.items()], axis=1).dropna())
    late = int((d.index >= "2022").sum()); early = len(d) - late
    rng = np.random.default_rng(2)
    gap = (d.v27 * d.v8.std() / d.v27.std() - d.v8).to_numpy()
    gap = gap - gap.mean()                             # two versions truly equal, their real day-to-day gap kept
    a, b = drawn(gap, early, rng).sum(1), drawn(gap, late, rng).sum(1)
    print(f"two equal versions: the card's rule answers BETTER {((a + b > 0) & (b > 0)).mean():.0%} of the time")


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    stage4({r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())})
    if len(sys.argv) > 1:
        stage3(sys.argv[1])
