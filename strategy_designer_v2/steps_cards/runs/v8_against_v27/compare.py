"""v8 (the live file) against v27 as they would trade live, and over 110-day stretches (../V8_AGAINST_V27_RUN.md).
Reads finished records after the fact; writes nothing. From steps_cards:

  VENV_PYTHON ../../trading-bot/live/tools/portfolio_from_research.py v27 --coins "<v8_24coins's coins>" --out SCRATCH/v27_live
  VENV_PYTHON runs/v8_against_v27/compare.py SCRATCH/v27_live/portfolio.json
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
N = 110
sharpe = lambda x: x.mean() / x.std() * 365 ** 0.5          # noqa: E731
total = lambda x: (1 + x).prod() - 1                        # noqa: E731


def line(d, start):
    d = d[start:]; n = len(d); c = d.v8.corr(d.v27)
    f = {v: f"{(1 + total(d[v])) ** (365 / n) - 1:+.1%} a year, Sharpe {sharpe(d[v]):.2f}, fall {up.worst_fall(d[v]):.1%}" for v in d}
    print(f"from {start}: v8 {f['v8']} | v27 {f['v27']} | gap {sharpe(d.v27) - sharpe(d.v8):+.2f}, error {(2 * (1 - c) * 365 / n) ** .5:.2f}")


def main():
    live = pd.concat([pb.Book(538.0, f).daily().rename(v) for v, f in (("v8", pb.LIVE), ("v27", sys.argv[1]))], axis=1).dropna()
    print(f"As live ({len(live)} days)")
    for s in ("2016", "2022", "2025"):
        line(live, s)
    print(((1 + live).groupby(live.index.year).prod() - 1).mul(100).round(1).T.to_string())

    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    w = {v: {b["key"]: b["weight"] for b in json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())["books"]} for v in ("v8", "v27")}
    long = pd.DataFrame({v: cb.portfolio(w[v], rows, up.COMMON)[0] for v in w}).dropna()
    fresh = pd.DataFrame({v: pd.read_csv(FRESH / v / "days.csv", index_col="day", parse_dates=True).portfolio for v in w})
    print(f"\nResearch records ({len(long)} days) and the {len(fresh)} fresh days")
    roll = {v: long[v].rolling(N).mean() / long[v].rolling(N).std() * 365 ** 0.5 for v in long}
    gap, seen = (roll["v8"] - roll["v27"]).dropna(), sharpe(fresh.v8) - sharpe(fresh.v27)
    ret = long.v27.rolling(N).apply(lambda q: (1 + q).prod() - 1, raw=True).dropna()
    first = pd.Timestamp("2022-01-01") + pd.Timedelta(f"{N - 1}D")
    for lab, a in (("all years", None), ("from 2022", first)):
        g, r = gap[a:], ret[a:]
        print(f"{lab}: v8 ahead in {(g > 0).mean():.0%} of {len(g)} stretches, by {seen:.2f} or more in {(g >= seen).mean():.0%}; "
              f"v27's fresh return is its {(r <= total(fresh.v27)).mean():.0%} point")
    for v in long:
        k = up.at_fall(long[v])["scale"]; x = k * fresh[v]
        both = {s: round(sharpe(pd.concat([long[v][s:], fresh[v]])), 2) for s in ("2016", "2022")}
        print(f"{v}: fresh days at the size of a 20 % fall (x {k}): {total(x):+.1%}, fall {up.worst_fall(x):.1%}; Sharpe with the fresh days {both}")


if __name__ == "__main__":
    main()
