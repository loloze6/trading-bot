"""C1 of RUN.md: the bot on and after a first large day.   VENV_PYTHON -W ignore later/double/bot_large_day.py   -> later/double/tables/bot_large_day.json
Why this can't leak: a description of the bot's finished replay; the day is known at its close and what is counted starts there."""
import json
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; FA = H.parents[1]; ev = pd.DatetimeIndex(json.loads((H / "tables/first_day.json").read_text())["cases"].keys()); bot = pd.read_csv(FA / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; out = {}; rng = np.random.default_rng(0)
HH, GG, N = [], [], []
for f, a, z in (("to_2021", "2018-09-02", "2021-12-31"), ("from_2022", "2022-01-01", "2026-08-31")):
    x = pd.read_csv(FA / f"bot_by_strategy_{f}.csv.gz", parse_dates=["day"]); p = pd.read_csv(FA / f"bot_positions_{f}.csv.gz", parse_dates=["day"]); ix = pd.date_range(a, z); n = p.groupby("day").coin.nunique().reindex(ix).ffill(); s = p.groupby("day").held.sum(); assert (x.groupby("day").held.sum().reindex(ix).fillna(0) - s.reindex(ix).fillna(0)).abs().max() < 1e-3, "strategies do not add up to the bot"
    k = ["day", "coin", "strategy", "bar"]; w = x.groupby(k)[["held", "gross"]].sum().unstack([1, 2, 3]); HH.append((ix, w["held"].reindex(ix).fillna(0).to_numpy(), w["gross"].reindex(ix).fillna(0).to_numpy(), n.to_numpy(float)))
R = []
for ix, h, g, n in HH:
    net = bot.reindex(ix).fillna(0).to_numpy(); size = h.sum(1) / n; T = len(ix); isev = ix.isin(ev)
    for i in range(1, T - 1):
        if not isev[i] and isev[max(0, i - 10):i + 11].any(): continue          # ordinary days: none within 10 days of a case
        r = {"t": ix[i], "case": bool(isev[i]), "size into": size[i], "size 1 d after": size[i + 1], "size 5 d": size[min(i + 5, T - 1)], "size 10 d": size[min(i + 10, T - 1)], "net that day": net[i], "net 1-5": net[i + 1:i + 6].sum(), "net 6-10": net[i + 6:i + 11].sum(), "net 11-20": net[i + 11:i + 21].sum()}
        h0 = h[i]
        for k in (5, 10):
            hs, gs, ns = h[i + 1:i + 1 + k], g[i + 1:i + 1 + k], n[i + 1:i + 1 + k, None]; old = np.where(np.sign(hs) == np.sign(h0), np.minimum(np.abs(hs), np.abs(h0)), 0.); a = np.abs(hs); part = np.divide(old, a, out=np.zeros_like(a), where=a > 0); r |= {f"kept pts {k}": 100 * (gs * part / ns).sum(), f"added pts {k}": 100 * (gs * (1 - part) * (a > 0) / ns).sum(), f"kept held {k}": 100 * (old / ns).sum(), f"added held {k}": 100 * ((a - old) / ns).sum(), f"inside the day pts {k}": 100 * (gs * (a == 0) / ns).sum()}
        R.append(r)
R = pd.DataFrame(R); R["y"] = R.t.dt.year; E, O = R[R.case], R[~R.case]; print(len(E), "cases,", len(O), "ordinary days"); e = lambda x: x.std() / len(x) ** .5
def show(n, t): t = pd.DataFrame(t); print("\n" + n + "\n", t.to_string()); out[n] = json.loads(t.to_json(orient="index"))
P = {"2018-21": lambda x: x.y <= 2021, "2022-26": lambda x: x.y >= 2022} | {str(y): (lambda x, y=y: x.y == y) for y in range(2018, 2027)}
def sizes(m): a, b = E[m(E)], O[m(O)]; return {"cases": len(a), **{k: f"{100 * a[k].mean():.1f} ({100 * b[k].mean():.1f})" for k in ("size into", "size 1 d after", "size 5 d", "size 10 d")}}
show("Size held, % of the account (ordinary days)", {n: sizes(m) for n, m in P.items()})
def gains(m): a, b = E[m(E)], O[m(O)]; b_ = b.groupby("y")[["net that day", "net 1-5", "net 6-10", "net 11-20"]].mean(); d = a[b_.columns] - b_.loc[a.y].set_axis(a.index); return {"cases": len(a), **{k: f"{100 * a[k].mean():.2f}; {100 * d[k].mean():+.2f} ({100 * e(d[k]):.2f}); {int((a[k] > 0).sum())}" for k in b_}}
show("Net gain, points of the account; beside ordinary days of the year (error); cases above 0", {n: gains(m) for n, m in P.items()})
def parts(m, k):
    a, b = E[m(E)], O[m(O)]; o = {"cases": len(a)}
    for p in ("kept", "added"):
        bps = lambda x: 1e4 * x[f"{p} pts {k}"].sum() / x[f"{p} held {k}"].sum(); bo = np.array([bps(a.iloc[rng.integers(0, len(a), len(a))]) for _ in range(1000)]) if len(a) > 2 else np.array([np.nan]); b_ = b.groupby("y")[f"{p} pts {k}"].mean(); d = a[f"{p} pts {k}"] - b_.loc[a.y].to_numpy(); o |= {f"{p}: points": f"{a[f'{p} pts {k}'].mean():.3f}; {d.mean():+.3f} ({e(d):.3f}); {int((a[f'{p} pts {k}'] > 0).sum())}", f"{p}: bps a unit a day (ordinary)": f"{bps(a):.0f} ({bo.std():.0f}); {bps(b):.0f}", f"{p}: size": f"{a[f'{p} held {k}'].mean() / k:.1f} ({b[f'{p} held {k}'].mean() / k:.1f})"}
    return o
for k in (5, 10): show(f"Days 1 to {k}: what was held going in and is kept; what was added. Points: mean; beside ordinary days (error); above 0. Size: % of the account a day", {n: parts(m, k) for n, m in P.items()})
Q = E[E.y >= 2022][["t", "size into", "size 1 d after", "net that day", "net 1-5", "added pts 5", "kept pts 5"]]; Q = Q.assign(**{c: (100 * Q[c]).round(2) for c in ("size into", "size 1 d after", "net that day", "net 1-5")}).round(3); print(Q.to_string()); out["cases since 2022"] = json.loads(Q.assign(t=Q.t.astype(str)).to_json(orient="records")); (H / "tables/bot_large_day.json").write_text(json.dumps(out, indent=1) + "\n")
