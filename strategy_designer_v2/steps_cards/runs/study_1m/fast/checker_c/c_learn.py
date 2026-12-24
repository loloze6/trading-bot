"""Direction 2's trees on "the 25 most traded of each day" (learning/at_the_time.py, `list`): dollar pairs? a perpetual at that date? and the result on those only.
  LEARN_CACHE=DIR VENV_PYTHON c_learn.py teach | judge
teach: THEIR code, unchanged, only its output folder is mine (what the model said is theirs; Checker B rebuilds it). judge: my own account of the money, on my own hourly closes.
WRITTEN BEFORE THE RESULT: a bet counts only on a coin whose Binance perpetual had paid a first funding by then (the archive starts 2020-01, so 2018 and 2019 have none). Same positions, nothing taught again; money = equal
parts over the coins allowed that hour. Read beside it: the same days (2020, 2021) with all coins; longs on every coin with shorts only where a perpetual existed.
Why this can't leak: as at_the_time.py; a perpetual counts from its first payment on."""
import sys, os, runpy, pathlib
D = "/root/m1/"; L = "/root/learn/"
if sys.argv[1] == "teach":
    os.makedirs(D + "tables", exist_ok=True); p = str(pathlib.Path(__file__).resolve().parent.parent / "learning"); sys.path[:0] = [p, p + "/.."]; import walk; walk.RES = pathlib.Path(D + "tables"); sys.argv = ["at_the_time.py", "list"]; runpy.run_path(p + "/at_the_time.py", run_name="__main__")
else:
    import numpy as np, pandas as pd
    z = np.load(D + "hours.npz"); A = pd.Timestamp("2017-08-17"); names = [n[:-4] for n in z["names"]]; C = pd.DataFrame(z["c"], pd.date_range(A, periods=len(z["c"]), freq="h"), names)
    o = pd.read_pickle(L + "time_list.pkl"); pos, M = o["pos"].fillna(0), o["trade"].fillna(False).astype(bool); print("coins ever on the list", int(M.any().sum()), "| without a dollar pair in my own download:", [c for c in M.columns[M.any()] if c not in names])
    k = [c for c in pos if c in names]; pos, M = pos[k], M[k]; P = C[k].reindex(pos.index).ffill(); f = pd.read_pickle(D + "funding.pkl"); f["c"] = f.pair.str[:-4].str.replace("^1000", "", regex=True); born = f.groupby("c").t.min(); ix = pos.index; now = ((ix - pd.Timestamp(0)) // pd.Timedelta("1min") + 60).to_numpy()
    perp = pd.DataFrame(np.array([now >= born.get(c, 1 << 60) for c in k]).T, ix, k); fr = f.assign(h=pd.to_datetime((f.t // 60) * 60 * 60, unit="s")).pivot_table(index="h", columns="c", values="rate").reindex(index=ix, columns=k)
    pay = fr.where(fr.notna(), other=np.where((ix.hour % 8 == 0)[:, None] & ~perp.to_numpy(), 1e-4, 0.))
    def acc(p, allow, late=0, cost=9.5e-4):
        """The position of the close of hour t earns hour t+1; one coin's weight is 1 / the coins allowed that hour. Funding at 0, 8, 16 h, paid by who holds then: with no rate on file a long pays 0.01 %, a short gets nothing."""
        w = p.where(allow, 0).div(allow.sum(axis=1).replace(0, np.nan), axis=0).fillna(0); h = w.shift(1 + late).fillna(0); r = P.pct_change(fill_method=None).fillna(0); q = np.where(perp, h * pay, h.clip(lower=0) * pay)
        t = h.diff().abs(); u = p.where(allow, 0).shift(1 + late).fillna(0); real = (u.diff().abs() > 0); t = t.where(real, 0); return (h * r - t * cost).sum(axis=1) - pd.Series(np.nan_to_num(q).sum(1), ix), t, (h * r)
    def line(tag, p, allow, a="2018-04-01", z="2021-12-31"):
        out = []; 
        for late, c in ((0, 9.5e-4), (1, 9.5e-4), (0, 15e-4), (0, 20e-4)): 
            y, t, g = acc(p, allow, late, c); d = y.resample("D").sum()[a:z]; s = lambda x: x.mean() / x.std() * 365 ** .5; out.append(s(d)); 
            if not late and c == 9.5e-4: tv = d.mean() / d.std() * len(d) ** .5; yr = " ".join(f"{y1}:{s(v):.2f}" for y1, v in d.groupby(d.index.year)); per = 1e4 * g[a:z].sum().sum() / t[a:z].sum().sum(); n = allow[a:z].sum(axis=1).mean()
        print(f"{tag:52s} Sharpe {out[0]:5.2f} (t {tv:5.2f}) | late {out[1]:5.2f} | 15 bps {out[2]:5.2f} | 20 bps {out[3]:5.2f} | {per:4.1f} bps a dollar traded | coins {n:4.1f} | {yr}", flush=True)
    b = pos != 0; on = b & M
    print("of 100 coin-hours on the list, with a perpetual then:", {y: round(100 * float((perp & M)[ix.year == y].sum().sum() / M[ix.year == y].sum().sum())) for y in range(2018, 2022)}, "| of 100 hours held:", {y: round(100 * float((perp & on)[ix.year == y].sum().sum() / on[ix.year == y].sum().sum())) for y in range(2018, 2022)})
    sh = on & (pos < 0); print("shorts, of 100 hours held", round(100 * sh.sum().sum() / on.sum().sum()), "| shorts with no perpetual then, of 100 shorts:", {y: round(100 * float((sh & ~perp)[ix.year == y].sum().sum() / sh[ix.year == y].sum().sum())) for y in range(2018, 2022)}); print("coins on the list with a perpetual to 2021:", int((perp & M).any().sum()))
    line("as claimed, all the list", pos, M); a = "2020-01-01"; line("all the list, 2020 and 2021", pos, M, a); line("with a perpetual then, 2020 and 2021", pos, M & perp, a); line("  without our 25", pos, M & perp & ~pd.DataFrame(np.isin(k, "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split())[None].repeat(len(ix), 0), ix, k), a)
    line("no perpetual then, 2020 and 2021", pos, M & ~perp, a); line("longs only, all the list, 2018 on", pos.clip(lower=0), M); line("longs all, shorts only with a perpetual, 2018 on", pos.where((pos > 0) | perp, 0), M); line("longs all, shorts only with a perpetual, 2020 on", pos.where((pos > 0) | perp, 0), M, a); line("with a perpetual, longs, 2020 on", pos.clip(lower=0), M & perp, a); line("with a perpetual, shorts, 2020 on", pos.clip(upper=0), M & perp, a)
