"""Dig 7, falls, 1b: a fight or a slide?   VENV_PYTHON falls/fight.py fetch|read   -> falls/tables/fight*.csv
Written before looking. Is it prices going down AND up again on the way (buyers already there) that announces the return, or only how much they swing?
AT THE SIGN, over the 24 hours that end there: SWING = mean |hourly move| over that of 30 days (the average coin's own hours; B26's measure is the coins' mean, beside); STRAIGHT = distance over the sum of |hourly moves|; UP HOURS = sum of the hours that rose, in usual hours; DOLLARS = traded over the 30-day usual; BIGGEST HOUR = its share of the 24 hours' sum of moves.
 NB: in a fall, up hours / all moves = (1 - straight) / 2: "the up hours' share" and "straight" are one reading, not two. UP HOURS in usual hours = swing x that share: it is a fight only if it says more than SWING; so STRAIGHT is read inside each half of swing.
LISTS: (a) design's moments on the 24 live coins; (b) THE COINS OF THE TIME: each quarter the 25 most traded on Binance spot over the 90 days before (listed 90 days, dead ones in, the 4 final coins, dollars, currencies, wrapped and leveraged tokens out), the design's sign made on them (highest fifth of the year before, over 67 %, 72 h between), paid on them: next 24 h an hour later; a coin that stops counts at its last price. My own rebuild of the checker's list (its prices are not here): its averages +/- mine are printed beside.
 Both periods, link and halves with the cut known at the time (20 earlier moments). COUNTED with the 27 before: 32 things. NAMED if same sign in both periods and both lists and 2.5 errors over all years of (a) or (b). B26 itself on (b) is the first line: it was not read there by me.
EXPECTED: B26 holds on (b), smaller; swing does it; straight adds nothing inside the halves; dollars a little.
Why this can't leak: all at closes up to the sign; bought an hour later; lists from the days before the quarter."""
import sys, io, time, zipfile, urllib.request, urllib.error, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, moments as M
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from why import save, HERE, T, H1
import json
F = Path.home() / "perp_1m/time25.pkl"; BAD = {"ICP", "CVX", "QNT", "MANA", "USDC", "BUSD", "TUSD", "PAX", "USDP", "USDS", "USDSB", "FDUSD", "DAI", "SUSD", "UST", "USTC", "EUR", "GBP", "AUD", "TRY", "BRL", "RUB", "UAH", "NGN", "ZAR", "IDRT", "BIDR", "BVND", "BKRW", "PAXG", "WBTC", "WBETH", "BNSOL", "AEUR", "EURI", "USD1", "XUSD", "USDE", "BFUSD", "RLUSD", "VAI", "XAUT"}
def lists():
    d = pd.read_pickle("/root/study_cache/binance_daily.pkl"); d = d[d.pair.str.endswith("USDT")]; d["c"] = d.pair.str[:-4]; d = d[~d.c.isin(BAD) & ~d.c.str.contains(r"(?:UP|DOWN|BULL|BEAR)$", regex=True) | d.c.isin({"JUP", "SUPER"})]; v = d.pivot_table(index="day", columns="c", values="value"); v.index = pd.to_datetime(v.index); o = {}
    for q in pd.date_range("2018-01-01", "2026-07-01", freq="QS"): w = v[q - pd.Timedelta("90D"):q - pd.Timedelta("1D")]; ok = w.notna().sum() >= 80; ok &= w.iloc[-1].notna(); o[q] = list(w.sum()[ok].sort_values(ascending=False).index[:25])
    return o
def month(a):
    c, m = a
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/1h/{c}USDT-1h-{m}.zip", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4, 7]); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); ms = d[0].where(d[0] < 1e14, d[0] // 1000); return pd.DataFrame({"c": d[4].to_numpy(), "v": d[7].to_numpy()}, pd.to_datetime(ms.astype("int64"), unit="ms").dt.floor("h"))
def fetch():
    L = lists(); need = {}
    for q, cs in L.items(): [need.setdefault(c, []).append(q) for c in cs]
    jobs = [(c, str(m)) for c, qs in need.items() for m in pd.period_range(max(min(qs) - pd.DateOffset(months=14), pd.Timestamp("2017-08-01")), min(max(qs) + pd.DateOffset(months=3), pd.Timestamp("2026-08-01")), freq="M")]; print(len(need), "coins", len(jobs), "months", flush=True)
    with ThreadPoolExecutor(24) as ex: g = list(ex.map(month, jobs))
    D = {}; [D.setdefault(c, []).append(x) for (c, _), x in zip(jobs, g) if x is not None]; D = {c: pd.concat(x).pipe(lambda z: z[~z.index.duplicated()].sort_index()) for c, x in D.items()}; pd.to_pickle((L, pd.DataFrame({c: x.c for c, x in D.items()}), pd.DataFrame({c: x.v for c, x in D.items()})), F); print("kept", len(D), "without a file", sorted(set(need) - set(D)))
def feats(P, V, mem):
    r = P.pct_change(fill_method=None); r = r.where(r.abs() < 1); r = r if mem is None else r.where(mem); av = r.mean(axis=1); a = av.abs(); us = a.rolling(720, min_periods=600).mean(); s = a.rolling(24).sum(); X = r.abs().rolling(24, min_periods=20).mean() / P.pct_change(fill_method=None).abs().rolling(720, min_periods=600).mean(); v = V if mem is None else V.where(mem); dv = (V.rolling(24, min_periods=20).mean() / V.rolling(720, min_periods=600).mean()); dv = dv if mem is None else dv.where(mem)
    return pd.DataFrame({"B26, coins' agitation": X.mean(axis=1), "swing of the average coin": s / 24 / us, "straight": np.log1p(av).rolling(24).sum().abs() / s, "up hours, in usual hours": av.clip(lower=0).rolling(24).sum() / us, "dollars traded": dv.mean(axis=1), "biggest hour's share": a.rolling(24).max() / s})
f = lambda v: f"{v.mean():+.2f} ({v.mean() / (v.std() / len(v) ** .5):+.1f}); {len(v)}" if len(v) > 4 else f"n {len(v)}"
def read():
    sys.path.insert(0, str(HERE.parent)); S = {}; ROOT = M.ROOT
    P = M.prices(); V = pd.concat({c: (lambda d: pd.to_numeric(d.volume, errors="coerce") * d.close)(pd.read_csv(ROOT / f"trading-bot/local_data/joined/kraken_{c}USD_1h.csv", index_col=0, parse_dates=True)) for c in P}, axis=1).reindex(P.index); k = pd.read_csv(HERE / "moments.csv", parse_dates=["known at"]).query("list == 'design'")["known at"]; y = pd.read_csv(HERE / "moments_after.csv", parse_dates=["known at"]).query("list == 'design'").set_index("known at")["after 24 h %"]; Z = feats(P, V, None); Z.index += H1; S["design's moments, 24 live coins"] = Z.reindex(k).assign(y=y.reindex(k).to_numpy())
    L, C, W = pd.read_pickle(F); ix = pd.date_range("2017-09-01", "2026-08-31 23:00", freq="h"); C, W = C.reindex(ix).ffill(limit=6), W.reindex(ix); mem = pd.DataFrame(False, ix, C.columns)
    for q, cs in L.items(): mem.loc[(ix >= q) & (ix < q + pd.DateOffset(months=3)), [c for c in cs if c in C]] = True
    a = C.pct_change(fill_method=None).abs(); X = (a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean()).where(mem & C.notna()); Q = {}
    for m in pd.period_range("2018-07", "2026-08", freq="M"): z = X[(ix >= m.start_time - pd.DateOffset(years=1)) & (ix < m.start_time)].iloc[::6].to_numpy().ravel(); z = z[np.isfinite(z)]; Q[m] = np.quantile(z, .8) if len(z) > 2000 else np.nan
    n = X.notna().sum(axis=1); sh = (X.gt(pd.Series(ix.to_period("M").map(Q), ix).astype(float), axis=0) & (C < C.shift(24))).sum(axis=1) / n.where(n >= 12); k = []
    for u in sh.index[(sh > .67).to_numpy()]:
        if not k or u - k[-1] > pd.Timedelta("72h"): k.append(u)
    Cf = C.ffill(); G = 100 * (Cf.shift(-25) / Cf.shift(-1) - 1).where(mem & C.notna()).mean(axis=1); Z = feats(C, W, mem); S["coins of the time, own sign"] = Z.reindex(k).assign(y=G.reindex(k)); S["coins of the time, own sign"].index += H1; R = []; J = json.loads((HERE.parent / "checker/falls_moments.json").read_text()); print("the checker's coins of the time:", str(J["(3) THE COINS OF THE TIME, 25, dead in"])[:420])
    for l, z in S.items(): z = z.dropna(subset=["y"]); S[l] = z; print(l, "mean next 24 h:", {e: f(z.y[(z.index >= a) & (z.index < b)]) for e, a, b in (("2018-21", "2018", "2022"), ("2022-26", "2022", "2027"))}, "by year", {int(q): f"{v.mean():+.1f} ({len(v)})" for q, v in z.y.groupby(z.index.year)}, "worst", round(z.y.min(), 1))
    for l, z in S.items():
        for c in [c for c in z if c != "y"]:
            cut = z[c].expanding(20).median().shift(1); hi, ok = z[c] > cut, cut.notna(); r = {"list": l, "read": c}
            for e, a, b in (("2018-21", "2018", "2022"), ("2022-26", "2022", "2027"), ("all", "2018", "2027")): s = (z.index >= a) & (z.index < b); q = z[s][[c, "y"]].dropna(); u = q[c].corr(q.y, method="spearman"); r |= {f"{e}: link (errors)": f"{u:+.2f} ({u * len(q) ** .5:+.1f})"} | ({f"{e}: more": f(z.y[s & ok & hi]), f"{e}: less": f(z.y[s & ok & ~hi])} if e != "all" else {})
            R.append(r)
    save(R, "fight"); R = []
    for l, z in S.items():
        for e, a, b in (("2018-21", "2018", "2022"), ("2022-26", "2022", "2027")):
            s = z[(z.index >= a) & (z.index < b)].dropna(); h = s["swing of the average coin"] > s["swing of the average coin"].median(); t = s.straight > s.groupby(h).straight.transform("median"); q = s[["swing of the average coin", "straight", "dollars traded", "y"]].rank(); B = np.linalg.lstsq(np.c_[np.ones(len(q)), q.iloc[:, :3]], q.y, rcond=None); res = q.y - np.c_[np.ones(len(q)), q.iloc[:, :3]] @ B[0]; se = (res.var() * np.linalg.inv(np.c_[np.ones(len(q)), q.iloc[:, :3]].T @ np.c_[np.ones(len(q)), q.iloc[:, :3]]).diagonal()) ** .5; R.append({"list": l, "years": e, "much swing, a slide": f(s.y[h & t]), "much swing, a fight": f(s.y[h & ~t]), "little swing, a slide": f(s.y[~h & t]), "little swing, a fight": f(s.y[~h & ~t]), "together, errors of swing, straight, dollars": np.round(B[0][1:] / se[1:], 1)})
    save(R, "fight_inside")
if __name__ == "__main__": pd.set_option("display.width", 300); pd.set_option("display.max_columns", 40); pd.set_option("display.max_colwidth", 60); globals()[sys.argv[1]]()
