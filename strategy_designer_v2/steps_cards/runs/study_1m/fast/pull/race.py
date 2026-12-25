"""Dig 18, pull: the race and the reason (terms: head of pull.py).   STUDY_CACHE=/root/study_cache VENV_PYTHON pull/race.py days | runs | first | later   -> pull/tables/race_*.csv, reason_*.csv
days: the common-record days of every book let in at any date (outside git).   runs: the joined-price runs of the strategies held from 2022 that have none (outside git, /root/pull/joined).   first reads nothing after 2024-12-31. Refuses to read a gain if complete.json has a hole.
Sharpe of one window is noisy: only averages over many strategies and windows are read; one vote a window for errors."""
import json, os, sys, warnings; warnings.filterwarnings("ignore"); os.environ.setdefault("PRICE_SERIES", "joined" if sys.argv[1] == "runs" else "spot"); os.environ.setdefault("STUDY_CACHE", "/root/study_cache")
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; FA = HERE.parent; sys.path[:0] = [str(FA.parent), str(FA), str(FA / "calm")]; T = HERE / "tables"; O = Path("/root/pull")
import replay_days as rd, joined_replay as jo, look1 as L; from look5 import ratio
jr, bt, cn, STEPS = rd.jr, rd.bt, rd.cn, rd.STEPS; W = jo.W; BAR = lambda x: jr.ROWS[x]["bar"]; BARS = ("1d", "4h", "1h")
sh = lambda x: float(x.mean() / x.std() * 365 ** .5) if len(x) > 20 and x.std() > 0 else np.nan
def day_one(k): r = jr.ROWS[k]; d = bt.book_days(jr.up.record_dir(r), cn.common_record_coins()).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]; f = O / "days" / f"{jo.name(k)}.pkl"; f.parent.mkdir(exist_ok=True); d.to_pickle(f)
def days():
    R = pd.read_pickle(O / "who.pkl"); ks = sorted({x for v in R.values() for l in ("today", "pull") for x in v[l]["in"]}); ks = [k for k in ks if not (O / "days" / f"{jo.name(k)}.pkl").exists()]
    with ProcessPoolExecutor(4) as ex: list(ex.map(day_one, ks, chunksize=2))
    print(len(ks), "books")
def runs():
    assert cn.PRICE_SERIES == "joined"; R = pd.read_pickle(O / "who.pkl"); need = {}
    for k, v in R.items():
        if k >= 18:
            for l in ("today", "pull"):
                for x in v[l]["held"]: need.setdefault(x, set()).add(k + 1)
    have = {x: set(ws) for x, ws, _ in jo.jobs()}; todo = [(x, sorted(ws - have.get(x, set())), jr.ROWS[x]) for x, ws in need.items() if ws - have.get(x, set())]; (O / "joined").mkdir(exist_ok=True); print(len(todo), "strategies with windows to run", flush=True); jo.RAW = O / "raw"
    def go(j):
        f = O / "joined" / f"{jo.name(j[0])}.csv.gz"
        if f.exists(): return j[0][-40:] + " there"
        try: d, s, bad = jo.one(j, None, "x"); d.to_csv(f, index=False, float_format="%.8g"); return f"{BAR(j[0])} {j[0][-50:]} {len(j[1])} windows, {s:.0f} s, not run {bad[:2]}"
        except Exception as e: return f"FAILED {j[0][-50:]} {type(e).__name__} {str(e)[:150]}"
    with ThreadPoolExecutor(4) as ex: [print(m, flush=True) for m in ex.map(go, sorted(todo, key=lambda j: BAR(j[0]) == "1h"))]
def frame(x, joined):
    if not joined:
        d = pd.read_pickle(O / "days" / f"{jo.name(x)}.pkl"); g = O / "fill" / f"{jo.name(x)}.pkl"; e = pd.read_pickle(g)[0] if g.exists() else None; return d if e is None else pd.concat([d, e]).sort_index()
    f = [p for p in (jo.OUT / f"{jo.name(x)}.csv.gz", O / "joined" / f"{jo.name(x)}.csv.gz") if p.exists()]; d = pd.concat([pd.read_csv(p, parse_dates=["day"]) for p in f]).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]; return d[~d.index.duplicated()]
K = L.cost()
def cents(idx):
    c = idx.get_level_values("coin").str.removesuffix("USD"); y = idx.get_level_values("day").year; q = {(a, b): (K.loc[a, b] if b >= 2022 and a in K.index else 9.5) for a, b in set(zip(c, y))}; return np.array([q[z] for z in zip(c, y)]) * 1e-4, np.array([bt.engine_cost(z) for z in c])
def cut(d, k): a, z = W[k]["test"]["start"], W[k]["test"]["end"]; i = d.index.get_level_values("day"); return d[(i >= a) & (i <= z)].fillna(0)
def book(R, l, last, joined=True):
    """the account's day: gross, less own costs with the daily strategies' orders netted by coin (most) or all netted (least), less funding"""
    o = []
    for k, v in R.items():
        if k + 1 > last: continue
        P = []
        for x, w in v[l]["held"].items(): d = cut(frame(x, joined and k >= 18), k) * w; own, eng = cents(d.index); P.append(d.assign(gross=d.ret + d.turn * eng, own=own, bar=BAR(x)))
        p = pd.concat(P); g = p.groupby(level=["day", "coin"]); q = lambda z: z.prev_pos.groupby(level=["day", "coin"]).sum().unstack("coin").sort_index()
        def net(z): u = q(z).fillna(0); t = (u.shift(-1) - u).abs(); t.iloc[-1] = u.iloc[-1].abs() * 0; return t.stack().rename_axis(["day", "coin"])      # traded at the day's end: the next day's position less this one
        dly = p[p.bar == "1d"]; rest = p[p.bar != "1d"]; e = pd.DataFrame({"gross": g.gross.sum(), "own": g.own.first(), "long": p.prev_pos.groupby(level=["day", "coin"]).sum().clip(lower=0)}); alone = g.turn.sum(); nd = net(dly).reindex(e.index).fillna(0); nr = rest.turn.groupby(level=["day", "coin"]).sum().reindex(e.index).fillna(0); al = net(p).reindex(e.index).fillna(0)
        nd = np.minimum(nd, dly.turn.groupby(level=["day", "coin"]).sum().reindex(e.index).fillna(0) + 1e-12); e["most"] = nd + nr; e["least"] = np.minimum(al, e.most); e["alone"] = alone
        o.append(pd.DataFrame({n: (e.gross - e[n] * e.own - e.long * .000237).groupby(level="day").mean() for n in ("alone", "most", "least")} | {"gross": e.gross.groupby(level="day").mean(), "traded": e.most.groupby(level="day").mean(), "traded hourly": (rest[rest.bar == "1h"].turn.groupby(level=["day", "coin"]).sum().reindex(e.index).fillna(0)).groupby(level="day").mean()}))
    return 1e4 * pd.concat(o).sort_index()
def main(mode):
    J = json.loads((T / "complete.json").read_text()); assert all(not J[k]["number of holes"] for k in J) and "spot" in J, "holes: nothing is read"
    R = pd.read_pickle(O / "who.pkl"); last = 27 if mode == "first" else 32; assert mode == "later" or W[last - 1]["test"]["end"] <= "2024-12-31"; PER = {"2018-21": ("2018", "2021"), "2022-24": ("2022", "2024")} | ({} if mode == "first" else {"2025-26": ("2025", "2026"), "2022-26": ("2022", "2026")}) | {"all": ("2018", "2026")}
    if all(v["today"]["held"] == v["pull"]["held"] for v in R.values()): print("the same strategies and weights at every date: no race"); reason(R, last, PER, mode); return     # added when who.csv was seen, before any gain
    A, B = book(R, "today", last), book(R, "pull", last); f = A.most.std() / B.most.std(); out = []
    for p, (a, b) in (PER | {str(y): (str(y), str(y)) for y in range(2018, 2025 if mode == "first" else 2027)}).items():
        r = {"years": p}
        for n in ("most", "least"): x, y = A[n][a:b], B[n][a:b] * f; d = y - x; u, e = ratio(d, pd.Series(1., d.index), d.index.to_period("W")); r |= {f"today, pull: Sharpe ({n} netted)": f"{sh(x):.2f}, {sh(y):.2f}", f"difference, bps a day ({n})": f"{u:+.3f} ({u / e:+.1f})"}
        r |= {"today, bps a day": round(A.most[a:b].mean(), 2), "traded a day today, pull, %": f"{A.traded[a:b].mean() / 100:.1f}, {B.traded[a:b].mean() * f / 100:.1f}", "of it hourly": f"{A['traded hourly'][a:b].mean() / 100:.1f}, {B['traded hourly'][a:b].mean() * f / 100:.1f}"}; out.append(r)
    out = pd.DataFrame(out); out.to_csv(T / f"race_{mode}.csv", index=False); print("the pull's book x", round(f, 3)); print(out.to_string())
    reason(R, last, PER, mode)
def reason(R, last, PER, mode):
    N = []; days_ = {}
    for k, v in R.items():
        if k + 1 > last: continue
        for x in v["today"]["in"]:
            if x not in days_: d = frame(x, False).fillna(0); own, eng = cents(d.index); days_[x] = (1e4 * (d.ret + d.turn * eng - d.turn * own - d.prev_pos.clip(lower=0) * .000237)).groupby(level="day").mean()
            z = days_[x][W[k]["test"]["start"]:W[k]["test"]["end"]]; N.append({"step": k, "year": int(W[k]["test"]["start"][:4]), "book": x, "bar": BAR(x), "held": x in v["today"]["held"], "refused": x not in v["pull"]["in"], "past": v["own"][x][0], "pulled": v["pulled"][x], "next": sh(z)})
    N = pd.DataFrame(N); N.to_csv(T / f"reason_votes_{mode}.csv", index=False); C = []
    for who_, Q in (("let in", N), ("held", N[N.held])):
        for p, (a, b) in PER.items():
            q = Q[Q.year.between(int(a), int(b))]; m = q.groupby(["step", "bar"]).next.mean().unstack()
            for b_ in BARS:
                z = q[q.bar == b_].dropna(subset=["next"]); s = m[b_].dropna() if b_ in m else pd.Series(dtype=float); r = {"who": who_, "years": p, "bar": b_, "windows": len(s), "strategies a window": round(len(z) / max(len(s), 1), 1), "past Sharpe": round(z.past.astype(float).mean(), 2), "pulled": round(z.pulled.astype(float).mean(), 2), "next window (error)": f"{s.mean():.2f} ({s.std() / max(len(s), 1) ** .5:.2f})"}
                if b_ != "1d": e = (m[b_] - m["1d"]).dropna() if b_ in m else pd.Series(dtype=float); r["less the daily ones (errors)"] = f"{e.mean():+.2f} ({e.mean() / (e.std() / len(e) ** .5):+.1f})" if len(e) > 2 else ""
                g = z[z.refused]; r["refused by the pull"] = len(g); r["refused: next; kept: next"] = f"{g.next.mean():.2f}; {z[~z.refused].next.mean():.2f}" if len(g) else ""; C.append(r)
    C = pd.DataFrame(C); C.to_csv(T / f"reason_{mode}.csv", index=False); print(C.to_string())
if __name__ == "__main__": pd.set_option("display.width", 320); pd.set_option("display.max_columns", 40); pd.set_option("display.max_colwidth", 60); {"days": days, "runs": runs}.get(sys.argv[1], lambda: main(sys.argv[1]))()
