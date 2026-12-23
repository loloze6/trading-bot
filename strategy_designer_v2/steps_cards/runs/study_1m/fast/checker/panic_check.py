"""panic_worst15, second look, after their code was opened: the checker's code with the choices the words did not give (log returns, 20 of the 30 days needed for a swing, 4 coins
at least, the index of the average coin), then what breaks it.  CACHE=DIR VENV_PYTHON panic_check.py  -> panic.json
Asked: do two codes agree; how many separate panics; t by panic, by week, by month; the few best panics out; each choice moved; each coin's first 90 days out; costs.
Why this can't leak: as panic.py; days to 2021-12-31 only."""
import json, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import panic as P
def rule(C, fell=4, deep=3, keep=24, usual=30, few=4, least=2 / 3, rank="log", way="index"):
    X = C.ffill(limit=96); lr = np.log(X).diff(); n = usual * 96; q = round(fell * 4); m = lr.mean(axis=1); a = m.rolling(q).sum() / (m.rolling(n, min_periods=int(n * least)).std() * q ** .5)
    z = np.log(X / X.shift(q)) / (lr.rolling(n, min_periods=int(n * least)).std() * q ** .5)
    if way == "mean": a = z.mean(axis=1)
    on = a <= -deep; k = z.where(on, axis=0).where(C.notna()); N = k.notna().sum(axis=1); R = k.rank(axis=1); w = -(2 * R.sub(1).div(N - 1, axis=0) - 1); w = w.where(N >= few); return w.ffill(limit=round(keep * 4) - 1).fillna(0), on & (N >= few)
def one(a):
    name, kw, late, cost, first = a; C = P.load(first_days=first); w, on = rule(C, **kw); d = P.daily(P.pay(w, C, late=late, cost=cost), w); return name, d, w.abs().sum(axis=1).to_frame("held") if name == "as theirs" else None, on if name == "as theirs" else None
if __name__ == "__main__":
    c = 9.5e-4; J = [("as theirs", {}, 0, c, 0), ("15 min late", {}, 1, c, 0), ("30 min late", {}, 2, c, 0), ("double cost", {}, 0, 2 * c, 0), ("no cost", {}, 0, 0, 0), ("15 bps", {}, 0, 15e-4, 0)]
    J += [(f"{k} {v}", {k: v}, 0, c, 0) for k, vs in (("fell", (2.67, 5.33)), ("deep", (2, 2.5, 3.5, 4)), ("keep", (16, 32)), ("usual", (20, 40)), ("few", (2, 6, 8, 10)), ("least", (.8, 1.))) for v in vs] + [("average of the coins' own swings", {"way": "mean"}, 0, c, 0), ("without each coin's first 90 days", {}, 0, c, 90)]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, J))
    out = {n: {"t": P.t(d), "sharpe": P.sh(d), "by year": {int(y): P.sh(g) for y, g in d.groupby(d.index.year) if g.std() > 0}} for n, d, _, _ in R}
    C = P.load(); w, on = rule(C); x = P.pay(w, C); held = w.shift(1).abs().sum(axis=1) > 0; start = held & ~held.shift(1, fill_value=False); num = start.cumsum(); late = x.where(held | held.shift(1, fill_value=False)); g = x.groupby(num).sum()[1:]; L = held.groupby(num).sum()[1:] / 96
    when = pd.Series(x.index, num.to_numpy()).groupby(level=0).first()[1:]; tt = lambda s: round(float(s.mean() / s.std() * len(s) ** .5), 2); top = g.sort_values(ascending=False); d = R[0][1]
    ser = pd.read_csv("../crowd/daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0] if P.Path("../crowd/daily.csv.gz").exists() else None
    out["by panic"] = {"separate panics": len(g), "t by panic": tt(g), "t by week": tt(d.resample("W").sum()), "t by month": tt(d.resample("M" if pd.__version__ < "2.2" else "ME").sum()), "won, of 100": round(100 * float((g > 0).mean())), "sum %": round(100 * float(g.sum()), 1), "best 5 %": [[str(when[i].date()), round(100 * float(v), 1), round(float(L[i]), 1)] for i, v in top[:5].items()], "worst 3 %": [[str(when[i].date()), round(100 * float(v), 1)] for i, v in top[-3:].items()],
      "t by panic without the best 3, 5": [tt(top[3:]), tt(top[5:])], "panics a year": {int(k): int(v) for k, v in when.dt.year.value_counts().sort_index().items()}, "gain by year %": {int(k): round(100 * float(v), 1) for k, v in g.groupby(when.dt.year).sum().items()}, "t of the last panics (from 2020-10, 15 coins or more)": tt(g[when >= "2020-10-15"]), "and before": tt(g[when < "2020-10-15"])}
    b = np.random.default_rng(1).choice(g.to_numpy(), (20000, len(g))).sum(axis=1); out["by panic"]["panics drawn again: total under 0, of 100"] = round(100 * float((b <= 0).mean()), 2)
    if ser is not None: j = pd.concat([d, ser], axis=1).dropna(); out["largest gap with their day"] = float((j.iloc[:, 0] - j.iloc[:, 1]).abs().max())
    P.Path(__file__).with_name("panic.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in out.items(): print(k, v)
