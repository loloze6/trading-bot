"""Second draw, own code, stage 1: every book of both draws.   VENV_PYTHON second_check.py   -> second_check.csv, /root/chk/read2.pkl
Why this can't leak: finished records read after the fact; measures "to 2021" use only windows ended by 2021-12-31, cut before the drift is computed."""
import csv, json, pathlib, sys, contextlib, io, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
import later_build as B, later_check as C
from second_origin import origin
D, K = pathlib.Path("/root/chk/d2"), pathlib.Path("/root/chk"); LEAN = B.LEAN
def mine(a):
    t, r = a; n = f"{int(r['n']):03d}"; o = K / f"cache/{t}_{n}.pkl"
    if o.exists(): return
    f = LEAN / "04_backtest" / r["run"] / "common/backtests" / r["id"]; pl = LEAN / "03_test_plan" / r["run"] / "plans" / f"{r['id']}.md"; h = B.hz(pl.read_text())
    if t == "e": e = B.job(("drawn", n, str(f), r["bar"], h, str(pl), str(K / f"cache/x_{n}.pkl"))); assert e is None, e
    d = pd.read_csv(f / "chart_bars.csv.gz", low_memory=False); d = d[d.coin.isin(B.CO)].copy(); d["timestamp"] = pd.to_datetime(d.timestamp); d["true"] = np.nan
    for c in d.coin.unique():
        p = B.DATA / f"kraken_{c}_{r['bar']}.csv"
        if p.exists(): q = pd.read_csv(p, usecols=["timestamp", "close"]); q["timestamp"] = pd.to_datetime(q.timestamp); m = d.coin == c; d.loc[m, "true"] = d.timestamp[m].map(q.drop_duplicates("timestamp").set_index("timestamp").close)
    d["true"] = d.true.fillna(d.close); cf = f / "config.json"; b = json.loads(cf.read_text())["strategies"].get("min_allocation_change") if cf.exists() else None
    B.END, keep = "2021-12-31", B.END; last = d.groupby(["coin", "window"]).timestamp.transform("max"); d = d[last.dt.strftime("%Y-%m-%d") > keep]; B.END = "2099"; N = B.nogrid(d, r["bar"], h, .2 if b is None else float(b)) if len(d) else None; B.END = keep
    pd.to_pickle(N, o)
def main():
    T = {"e": list(csv.DictReader((D / "draw2.csv").open())), "d1": list(csv.DictReader((D / "draw.csv").open()))}; J = [(t, r) for t in T for r in T[t] if r["machine"] == "checkerc"]
    with ProcessPoolExecutor(4) as ex: list(ex.map(mine, sorted(J, key=lambda j: j[1]["bar"] == "1d")))
    MK = C.market(); R, LD, GD, gap = [], {}, {}, []
    for t, m in (("e", D / "made2"), ("d1", D / "made")):
        for r in T[t]:
            n = f"{int(r['n']):03d}"; d = pd.read_csv(m / f"{n}.days.csv.gz", parse_dates=["day"]); N = pd.read_csv(m / f"{n}.bets.csv.gz", index_col=0); Z = pd.read_csv(m / f"{n}.after.csv.gz", index_col=0); x = pd.read_csv(m / f"{n}.cases.csv.gz"); b = C.book(d); a, z = b[b.index < C.NEW], b[b.index >= C.NEW]; kd = B.kind((B.S / "03_test_plan" / r["run"] / "plans" / f"{r['id']}.md").read_text()); k, *_ = origin(r["run"], r["id"])
            sr = origin(r["run"], r["id"])[1]; k = "pattern" if k == "source" and any("backtest" in s for s in sr) else "brief" if k == "source" else k
            cd = x[x.f.notna() & (x.f != 0)].day.nunique(); e = json.loads((m / f"{n}.json").read_text())["early"]; st = (e.get("main_measure") or {}).get("statistic"); st = st.get("value", next((v for v in st.values() if isinstance(v, (int, float))), None)) if isinstance(st, dict) else None
            y = lambda v: float(v.mean() / v.std() * 365 ** .5) if len(v) > 30 and v.std() > 0 else np.nan
            q = dict(draw=2 if t == "e" else 1, n=int(r["n"]), key=t + n, id=r["id"][:60], machine=r["machine"], kind=k, family=C.fam(r["id"]), brief=r.get("brief", ""), bar=r["bar"], casedays=cd, dpast=len(a), dlater=len(z), **{f: C.tn(N[f]) for f in ("A", "B", "avg", "slp")}, **{f + "_after": C.tn(Z[f]) for f in ("A", "B", "avg", "slp")}, A_year=y(N.A) if cd >= 30 else np.nan, A_after_year=y(Z.A), ndays=len(N), ndays_after=len(Z), own=C.grid(x, kd) if cd else np.nan, prog_t=st, early=e.get("status"), past=C.sh(a.n), later=C.sh(z.n), later_gross=C.sh(z.g), past_cost=a.c.mean(), past_long=a.long.mean(), past_net_long=(a.long - a.short).mean(), later_alpha=C.sh(C.beta_out(z.n, MK)))
            for yy in range(2022, 2027): v = z.n[z.index.year == yy]; q[f"y{yy}"] = v.mean() / v.std() * 365 ** .5 if len(v) > 100 and v.std() > 0 else np.nan
            q["usable"] = cd >= 30 and len(a) >= 250 and len(z) >= 250; R.append(q); LD[q["key"]] = z.n; GD[q["key"]] = C.beta_out(z.n, MK)
            if r["machine"] == "checkerc":
                NA = pd.read_pickle(K / f"cache/{t}_{n}.pkl"); g = [abs(C.tn(Z[f]) - C.tn(NA[f])) for f in ("A", "B", "avg", "slp")]
                if t == "e": o = pd.read_pickle(K / f"cache/x_{n}.pkl"); j = d.assign(coin=d.coin.str.removesuffix("USD") + "USD").merge(o["own"], on=["day", "coin"], how="outer", suffixes=("", "_o")); g += [abs(C.tn(N[f]) - C.tn(o["nogrid"][f])) for f in ("A", "B", "avg", "slp")] + [float((j[c] - j[c + "_o"]).abs().max()) for c in ("ret", "prev_pos", "turn")] + [int(j.ret.isna().sum() + j.ret_o.isna().sum()), len(j)]
                gap.append((q["key"], g))
    R = pd.DataFrame(R); R.to_csv(pathlib.Path(__file__).with_name("second_check.csv"), index=False, float_format="%.5g"); pd.to_pickle((R, pd.DataFrame(LD), pd.DataFrame(GD), gap), K / "read2.pkl")
    G2 = pd.DataFrame([g for k, g in gap if k[0] == "e"], columns=["A2", "B2", "avg2", "slp2", "A", "B", "avg", "slp", "ret", "pos", "turn", "only one", "coin-days"]); print("my 20, largest gap / missing\n", G2.max().round(6).to_string(), "\nnan", G2.isna().sum().to_dict(), "total coin-days", G2["coin-days"].sum()); G1 = np.array([g for k, g in gap if k[0] == "d"], float); print("first draw's 15, after: largest gap", np.nanmax(G1, 0), np.isnan(G1).sum(0))
    print(R.groupby(["draw", "kind"]).agg(books=("n", "size"), usable=("usable", "sum")), R[(R.draw == 2) & ~R.usable][["n", "id", "casedays", "dpast", "dlater"]].to_string())
if __name__ == "__main__": main()
