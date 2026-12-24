"""The judge's two main lines made again another way (direction 1's: one row a strategy, coin and day, no sums before the account), and (a) without LUNA, said after the result.
  STUDY_CACHE=... VENV_PYTHON check_judge.py [partial]
Why this can't leak: it reads the judge's own inputs, 2022-2024 only."""
import gzip, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; os.environ["PRICE_SERIES"] = "spot"; sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parents[1])]
import bot_moving as m, fast, replay_days as rd
def rows(partial):
    jr = rd.jr; W = json.loads((m.B.RS / "04_backtest/windows/research_2016.json").read_text()); held = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]
    jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); bar = {j["k"]: j["bar"] for j in json.loads(m.JOBS.read_text())}; P = []
    for s in range(19, 28) if W[19]["test"]["start"] == m.A0 else range(m.W19, m.W27 + 1):
        t = W[s]["test"]
        for k, w in jr.weights(held[str(s)], None, "erc", frozenset(range(1, s + 1)), alls).items():
            if partial and bar[k] == "1h": continue
            d = pd.concat([pd.read_csv(f, parse_dates=["day"]) for f in (m.OUT / f"{m.name(k)}.csv.gz", m.D / "days_c" / f"{m.name(k)}.csv.gz") if f.exists()]); d = d[d.day.between(t["start"], t["end"]) & (d.window == f"w{s + 1}")].fillna(0); P.append(d.assign(k=k, ret=d.ret * w, prev_pos=d.prev_pos * w, turn=d.turn * w))
    x = pd.concat(P, ignore_index=True); x["coin"] = x.coin.str.removesuffix("USD"); q = x.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d"); L = m.lists(); key = lambda d: {str(pd.Timestamp(k).date()): set(v) for k, v in d.items()}
    T = key(L["top12"]); cost = np.array([9.5e-4 if c in T[k] else 15e-4 for c, k in zip(x.coin, q)]) * .82; e = x.coin.map({c: rd.bt.engine_cost(c) for c in x.coin.unique()})
    fd = pd.read_pickle("/root/pos_data/perps.pkl")["funding"].resample("D").sum(min_count=1); fd.columns = [m.base(p) for p in fd]; f = fd.stack().reindex(pd.MultiIndex.from_frame(x[["day", "coin"]])).to_numpy(); net_pos = x.groupby(["day", "coin"]).prev_pos.transform("sum"); f = np.where(np.isnan(f), np.where(net_pos > 0, .000237, 0), f)
    x["e"], x["f"], x["cost"], x["q"], x["bar"] = e, f, cost, q, x.k.map(bar); return x
def line(x, M):
    on = {c: M[c] for c in M}; now = np.array([c in on and bool(on[c].get(d, False)) for d, c in zip(x.day, x.coin)]); was = np.array([c in on and bool(on[c].get(d, False)) for d, c in zip(x.day - pd.Timedelta("1D"), x.coin)])
    net = (x.ret + x.turn * x.e - x.prev_pos * x.f) * now - (x.turn * now + x.prev_pos.abs() * (now != was)) * x.cost; n = x[now].groupby("day").coin.nunique(); d = (net.groupby(x.day).sum() / n).reindex(pd.date_range(m.A0, "2024-12-31")).fillna(0); return {"sharpe": round(float(fast.sh(d)), 2)} | {int(y): round(float(fast.sh(v)), 2) for y, v in d.groupby(d.index.year)}
if __name__ == "__main__":
    partial = "partial" in sys.argv; x = rows(partial)
    Ma, Mf = m.member("a"), m.member("fixed"); out = {"(a)": line(x, Ma), "fixed": line(x, Mf), "(a) without LUNA": line(x, Ma.assign(LUNA=False)), "fixed without LUNA": line(x, Mf.assign(LUNA=False)) if "LUNA" in m.OURS else "LUNA is not one of ours"}
    for k, v in out.items(): print(k, v)
    (HERE / f"tables/check_judge{'_partial' if partial else ''}.json").write_text(json.dumps(out, indent=1) + "\n")
