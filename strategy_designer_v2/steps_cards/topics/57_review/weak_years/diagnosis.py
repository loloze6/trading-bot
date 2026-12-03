"""The weak years' diagnosis (runs/WEAK_YEARS_RUN.md): the portfolio's coin-days by the coin's market profile, in the
weak years and the others. No model call, no engine. WHY THIS CANNOT LEAK: records read after the fact; a coin-day's
profile uses closes up to the day before."""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import combine as cb  # noqa: E402
import update as up  # noqa: E402
import boxes as bx  # noqa: E402

WEAK = (2022, 2025, 2026)
ORDER = ["rising calm", "rising agitated", "choppy calm", "choppy agitated", "falling calm", "falling agitated", "not known yet"]


def frame():
    """One row per coin-day of version v6: the portfolio's return, its net position, the coin's profile at the previous
    close, holding's return, the day's number of coins."""
    books = json.loads((cb.REG / "books.json").read_text())
    rows = {r["key"]: r for r in books}
    port = json.loads((cb.FUNC / "portfolios" / "v6" / "portfolio.json").read_text())
    weights = {b["key"]: b["weight"] for b in port["books"]}
    ret, pos = [], []
    for k, w in weights.items():
        cr = cb.coin_returns(rows[k], up.COMMON)
        cr = cr[~cr.index.duplicated()]
        ret.append(cr.ret.rename(k) * w)
        pos.append(cr.position.groupby(level="coin").shift(1).rename(k) * w)      # the position held into the day
    R, P = pd.concat(ret, axis=1), pd.concat(pos, axis=1)
    d = pd.DataFrame({"port": R.sum(axis=1, min_count=1), "pos": P.sum(axis=1, min_count=1)}).dropna(subset=["port"]).reset_index()
    parts = []
    for coin, g in d.groupby("coin"):
        prof = bx.profiles(coin).shift(1)                                         # known at the previous close
        hold = up.close_to_close(coin)
        parts.append(g.assign(profile=g.day.map(prof).fillna("not known yet").values, hold=g.day.map(hold).values))
    d = pd.concat(parts, ignore_index=True)
    d["n"] = d.groupby("day").coin.transform("count")
    d["contrib"] = d.port / d.n
    return d


def main():
    d = frame()
    d["period"] = d.day.dt.year.map(lambda y: str(y) if y in WEAK else "the other years")
    out = []
    for period in [str(y) for y in WEAK] + ["the other years"]:
        g = d[d.period == period]
        years = g.day.dt.year.nunique()
        print(f"\n== {period}: {len(g)} coin-days; the portfolio's return {100 * g.contrib.sum() / years:+.1f} % a year (sum of daily returns); "
              f"holding {100 * (g.hold / g.n).sum() / years:+.1f} %")
        print(f"{'profile':18} {'coin-days %':>11} {'holding bps/day':>15} {'portfolio bps/day':>17} {'long %':>7} {'short %':>8} {'flat %':>7} {'adds % a year':>14} {'holding adds %':>15}")
        for p in ORDER:
            x = g[g.profile == p]
            if x.empty:
                continue
            row = {"period": period, "profile": p, "coin_days_share": round(len(x) / len(g), 4),
                   "holding_bps_day": round(1e4 * x.hold.mean(), 1), "portfolio_bps_day": round(1e4 * x.port.mean(), 2),
                   "long_share": round((x.pos > 1e-9).mean(), 3), "short_share": round((x.pos < -1e-9).mean(), 3),
                   "flat_share": round((x.pos.abs() <= 1e-9).mean(), 3),
                   "adds_pct_a_year": round(100 * x.contrib.sum() / years, 2),
                   "holding_adds_pct_a_year": round(100 * (x.hold / x.n).sum() / years, 1)}
            out.append(row)
            print(f"{p:18} {100 * row['coin_days_share']:11.1f} {row['holding_bps_day']:15.1f} {row['portfolio_bps_day']:17.2f} {100 * row['long_share']:7.0f} {100 * row['short_share']:8.0f} {100 * row['flat_share']:7.0f} {row['adds_pct_a_year']:14.2f} {row['holding_adds_pct_a_year']:15.1f}")
    pd.DataFrame(out).to_csv(HERE / "diagnosis.csv", index=False)


if __name__ == "__main__":
    main()
