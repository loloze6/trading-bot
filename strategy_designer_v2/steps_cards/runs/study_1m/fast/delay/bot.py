"""Direction 13, first part: how much of the BOT's own gain is left when its orders go 0, 1, 2, 5, 15, 30, 60, 240 minutes after the bar closes?
  STUDY_CACHE=DIR DELAY_CACHE=DIR VENV_PYTHON -W ignore delay/bot.py weights | run | test
Written before the result (2026-12-24, 01:50 Paris). A measure: nothing is chosen, no rule is proposed from it alone.
- THE TRADES: the strategies the replay without hindsight held (v28; 2018-09 to 2024-12), each one's recorded position bar by bar x its weight in the replay. A strategy decides at its bar's close; the order is the
  change of position. "sent" = the change of the NET position of a coin over all strategies at that minute (the bot sends one order a coin). Then by speed: strategies on 1d, 4h, 1h bars, each speed netted alone.
- Known limits: the strategies were confirmed on all years, 2022-24 included; from 2022 their recorded positions come from spot prices (the bot reads Kraken Futures'). Days from 2025 on are not read.
- PRICE: Binance spot, the first price of the minute (fetch.py), the same for the gain and for the delay. From 2022-03-22 also Kraken Futures' mark price.
- GAIN AT ONCE, bps a dollar traded, before costs = sum(position x move to the next decision) / sum(|orders|).
- LOST by waiting d minutes = sum(order x (price d minutes later / price at the close - 1)) / sum(|orders|). Exact for positions kept in dollars: every order, in and out, is late by d. Left = gain - lost.
- Uncertainty: sums by day; t = lost / its error over the days. By period (2018-09 to 2021, 2022 to 2024), by year, by orders that open or add against orders that close or cut, by hour of the day (00:00 UTC or not).
- READING: the delay costs the bot something real if lost at 1 minute is over 1 bps with t 2, in both periods. Waiting pays if lost is under 0 with |t| 3 (7 delays x 4 lines looked at), in both periods and in 5 years
  of the 7, by more than 2 bps.
EXPECTED: at 1 minute under 1 bps lost; at 60 minutes about 6 (finding 5: 6 bps in the first hour) for the daily ones; the hourly ones lose most of their gain in 4 hours. Waiting never pays.
Why this can't leak: positions are the record's, decided at closed bars; the first price used is the first of the minute that starts at the close; weights come from the windows before."""
import gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[3]; sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parents[1])]
import fetch as F
D = [1, 2, 5, 15, 30, 60, 240]; BAR = {"1d": 1440, "4h": 240, "1h": 60}; WF = F.CACHE / "weights.json"
def weights():
    import replay_days as rd
    jr = rd.jr; held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])})
    out = {k: {"start": W[int(k)]["test"]["start"], "end": min(W[int(k)]["test"]["end"], "2024-12-31"), "weights": {a: float(b) for a, b in jr.weights(hs, None, "erc", frozenset(range(1, int(k) + 1)), alls).items()}} for k, hs in held.items() if W[int(k)]["test"]["start"] < "2025"}
    WF.write_text(json.dumps(out)); print(len(out), "windows,", len({n for w in out.values() for n in w["weights"]}), "strategies,", min(w["start"] for w in out.values()), "to", max(w["end"] for w in out.values()))
def one(name):
    """{coin: (decision minutes, weighted position held from then)}; out of its windows the position is 0"""
    run, i = name.split("__", 1); bar = BAR[i.rsplit("_", 1)[1]]; W = json.loads(WF.read_text()); b = pd.read_csv(STEPS / "04_backtest" / run / "common/backtests" / i / "chart_bars.csv.gz", usecols=["coin", "timestamp", "position"]); b["t"] = pd.to_datetime(b.timestamp, format="ISO8601"); b = b[(b.t >= "2018-09-01") & (b.t < "2025")].drop_duplicates(["coin", "t"]); out = {}
    on = pd.concat([pd.Series(w["weights"][name], pd.date_range(w["start"], w["end"])) for w in W.values() if name in w["weights"]]); b["w"] = b.t.dt.normalize().map(on).fillna(0)
    for c, g in b.groupby("coin"):
        g = g.sort_values("t"); p = (g.position.fillna(0) * g.w).to_numpy(); m = ((g.t - F.START) // pd.Timedelta("1min")).to_numpy() + bar; gap = np.r_[np.diff(m) > 3 * bar, True]; p[gap] = 0; keep = np.r_[True, np.diff(p) != 0]; out[c.removesuffix("USD")] = (m[keep], p[keep])
    return name, bar, out
def net(parts):
    """The net position: (minutes, position) from many (minutes, position)."""
    m = np.concatenate([a for a, _ in parts]); d = np.concatenate([np.diff(np.r_[0, p]) for _, p in parts]); u, i = np.unique(m, return_inverse=True); x = np.zeros(len(u)); np.add.at(x, i, d); p = np.cumsum(x); p[np.abs(p) < 1e-10] = 0; return u, p
def orders(m, p, P):
    """One row an order that has a price: minute, order, position after, gain of the position until the next one, move after d minutes."""
    m, p = m[m < len(P) - 1], p[m < len(P) - 1]; o = np.diff(np.r_[0, p]); m2 = np.r_[m[1:], len(P) - 1]; last = np.flatnonzero(np.isfinite(P)); last = last[-1] if len(last) else -1; x0, x1 = P[m], P[np.minimum(m2, last)]; ok = np.isfinite(x0) & (m <= last)
    L = np.stack([np.where(m + d <= last, P[np.minimum(m + d, len(P) - 1)] / x0 - 1, 0) for d in D], 1); r = np.where(m2 > m, x1 / x0 - 1, 0); return np.c_[m, o, p, p * r, L][ok & ((np.abs(o) > 1e-9) | (np.abs(p) > 0))]
def rows(book, prices="spot"):
    out = []
    for c, (m, p) in book.items():
        f = F.CACHE / prices / f"{c}.npy"
        if f.exists(): x = orders(m, p, np.load(f, mmap_mode="r")); out.append(pd.DataFrame(x, columns=["m", "o", "p", "g", *D]).assign(coin=c))
    x = pd.concat(out); x["day"] = (F.START + pd.to_timedelta(x.m, unit="min")).dt.normalize() if hasattr(F.START + pd.to_timedelta(x.m, unit="min"), "dt") else pd.DatetimeIndex(F.START + pd.to_timedelta(x.m.to_numpy(), unit="min")).normalize(); return x
def line(x):
    """Gain and losses, bps a dollar traded, with t over days."""
    T = x.o.abs().sum()
    if not T: return None
    def s(v):
        v = v.groupby(x.day).sum(); w = x.o.abs().groupby(x.day).sum().reindex(v.index); r = v.sum() / T; e = ((v - r * w) ** 2).sum() ** .5 / T; return round(1e4 * float(r), 2), round(float(r / e), 1) if e else None
    g = s(x.g); return {"orders": int((x.o.abs() > 1e-9).sum()), "gain at once": g[0], "t": g[1], "lost": {d: s(x.o * x[d]) for d in D}}
def spread(m, p, P): 
    """The gain of a position is put on the day it was opened: long holdings weigh on one day. Split at each midnight so that days are days."""
    k = np.arange((m[0] // 1440 + 1) * 1440, min(m[-1], len(P) - 1), 1440); k = np.setdiff1d(k, m); u = np.r_[m, k]; i = np.argsort(u, kind="stable"); q = np.r_[p, p[np.searchsorted(m, k, side="right") - 1]]; return u[i], q[i]
def books():
    names = sorted({n for w in json.loads(WF.read_text()).values() for n in w["weights"]})
    with ProcessPoolExecutor(4) as ex: S = list(ex.map(one, names, chunksize=2))
    B = {}; P0 = np.empty(F.N)
    for lab, sel in (("sent", None), ("1d", 1440), ("4h", 240), ("1h", 60)):
        q = {}
        for _, bar, s in S:
            if sel in (None, bar):
                for c, x in s.items(): q.setdefault(c, []).append(x)
        B[lab] = {c: spread(*net(v), P0) for c, v in q.items()}
    return B, names
def show(lab, r): print(f"{lab:46s} orders {r['orders']:7d} | gain {r['gain at once']:6.1f} (t {r['t']}) | lost " + "  ".join(f"{d}': {a:.2f} ({b})" for d, (a, b) in r["lost"].items()), flush=True)
def run():
    B, names = books(); out = {"strategies": len(names)}; per = [("2018-09 to 2021", "2018", "2021"), ("2022 to 2024", "2022", "2024")]
    for pr in ("spot", "mark"):
        if pr == "mark" and not (F.CACHE / "mark").exists(): continue
        for lab, b in B.items():
            x = rows(b, pr); y = x.day.dt.year; e = out.setdefault(pr, {}).setdefault(lab, {})
            for n, a, z in per:
                q = x[(y >= int(a)) & (y <= int(z))]
                if not len(q): continue
                e[n] = line(q); show(f"{pr} {lab} {n}", e[n]); up = q.o * (q.p - q.o) >= 0      # adds to, or opens, a position
                for k, w in (("opens or adds", up), ("closes or cuts", ~up), ("at 00:00", q.m % 1440 == 0), ("at another hour", q.m % 1440 != 0)):
                    r = q[w]; r = line(r.assign(g=0.)) if len(r) else None
                    if r: r.pop("gain at once"); r.pop("t"); e[f"{n}, {k}"] = r
            e["by year"] = {int(k): line(q) for k, q in x.groupby(y)}
    (HERE / "bot.json").write_text(json.dumps(out, indent=1) + "\n")
def test():
    P = np.array([100., 101, 102, 103, 104, 105] + [110.] * 300, dtype="float32"); m, p = np.array([0, 100]), np.array([1., 0.]); x = orders(m, p, P); assert abs(x[0][3] - .10) < 1e-6 and abs(x[0][4] - .01) < 1e-6 and abs(x[1][4]) < 1e-6, x
    r = np.random.default_rng(0); P = 100 * np.exp(np.cumsum(r.normal(0, .001, 20000))); m = np.arange(0, 15000, 60); p = r.choice([-1., 0, 1], len(m)); p[-1] = 0; x = orders(m, p, P); late = sum(p[i] * (P[m[i + 1] + 15] / P[m[i] + 15] - 1) for i in range(len(m) - 1)); j = 4 + D.index(15); print("book really traded 15 minutes late:", round(late, 5), "| gain - lost:", round(x[:, 3].sum() - (x[:, 1] * x[:, j]).sum(), 5)); assert abs(late - x[:, 3].sum() + (x[:, 1] * x[:, j]).sum()) < 5e-3
    u, q = net([(np.array([0, 10]), np.array([1., 0])), (np.array([10, 20]), np.array([1., -1]))]); assert list(u) == [0, 10, 20] and list(q) == [1, 1, -1]; u, q = spread(np.array([10, 3000]), np.array([1., 0]), np.empty(9999)); assert list(u) == [10, 1440, 2880, 3000] and list(q) == [1, 1, 1, 0]; print("tests ok")
if __name__ == "__main__": {"weights": weights, "run": run, "test": test}[sys.argv[1]]()
