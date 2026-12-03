"""B22 (runs/B22_RUN.md): each family's return in a position, by the market's regime at the day's close. No model call,
no engine. WHY THIS CANNOT LEAK: a regime uses closes up to the day's close; the return read starts at that close."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "b17"))
import by_coin as bc  # noqa: E402

WEAK, LONG = (2022, 2025, 2026), 200
B = ("BTC above its 200-day mean", "BTC below its 200-day mean")
TH = ("under a third of the coins falling", "a third to two thirds falling", "over two thirds falling")


def regimes(table):
    """{day: state} for the two readings, each from closes up to that day."""
    btc = pd.read_csv(bc.coins.DATA / "kraken_BTCUSD_1d.csv", usecols=["timestamp", "close"])
    btc["day"] = pd.to_datetime(btc.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    c = btc.drop_duplicates("day").set_index("day").close.astype(float)
    m = c.rolling(LONG).mean()
    a = pd.Series(np.where(c > m, B[0], B[1]), index=c.index).where(m.notna())
    known = table[table.trend.notna()]
    share = known.assign(f=known.trend == "falling").groupby("day").f.mean()
    br = pd.cut(share, [-0.01, 1 / 3, 2 / 3, 1.01], labels=list(TH)).astype(object)
    return a, br


def spell(s):
    s = s.dropna()
    run = (s != s.shift()).cumsum()
    return int(s.groupby(run).size().median()), int(s.groupby(run).size().mean())


def t_of(x):
    day = x.groupby("day").ret.mean()
    w = day.resample("7D").sum()[day.resample("7D").count() > 0]
    t = w.mean() / w.std(ddof=1) * np.sqrt(len(w)) if len(w) > 8 and w.std(ddof=1) > 0 else float("nan")
    return 1e4 * x.ret.mean(), t, len(w)


def main():
    table = bc.coin_table()
    d, fam = bc.strategy_days(table)
    import json
    listed = json.loads((HERE.parent / "b17" / "families.json").read_text())      # the 131 candidates of B17, as written
    d = d[d.strategy.isin(set(listed))].copy()
    a, br = regimes(table)
    d["btc"], d["breadth"] = d.day.map(a), d.day.map(br)
    for name, s in (("BTC's long trend", a[a.index >= "2016-01-01"]), ("how many coins are falling", br[br.index >= "2016-01-01"])):
        print(f"{name}: a state lasts {spell(s)[0]} days (median), {spell(s)[1]} (mean)")
    weak = d.day.dt.year.isin(WEAK)
    out = []
    for f in ("falling or choppy markets, short", "falling markets, long", "rising markets, long"):
        g = d[d.family == f]
        print(f"\n=== {f}: {g.strategy.nunique()} strategies, {len(g)} coin-days in a position")
        print(f"{'the market at the close':38} {'days %':>6} | {'all: bps/day':>12} {'t':>6} | {'weak years':>10} {'t':>6} | {'other years':>11} {'t':>6} | strategies earning more here than in the first state")
        for col, states in (("btc", B), ("breadth", TH)):
            per = g.groupby(["strategy", col]).ret.mean().unstack()
            for st in states:
                x = g[g[col] == st]
                r = [t_of(x), t_of(x[weak.loc[x.index]]), t_of(x[~weak.loc[x.index]])]
                more = int((per[st] > per[states[0]]).sum()) if st != states[0] else None
                out.append({"family": f, "state": st, "share": round(len(x) / len(g), 3), "bps_day": round(r[0][0], 2), "t": round(r[0][1], 2),
                            "bps_day_weak_years": round(r[1][0], 2), "t_weak_years": round(r[1][1], 2),
                            "bps_day_other_years": round(r[2][0], 2), "t_other_years": round(r[2][1], 2), "strategies_earning_more_than_first_state": more})
                print(f"{st:38} {100 * len(x) / len(g):6.1f} | {r[0][0]:12.2f} {r[0][1]:6.2f} | {r[1][0]:10.2f} {r[1][1]:6.2f} | {r[2][0]:11.2f} {r[2][1]:6.2f} | {'' if more is None else f'{more} of {per.shape[0]}'}")
    pd.DataFrame(out).to_csv(HERE / "strategies_by_state.csv", index=False)


if __name__ == "__main__":
    main()
