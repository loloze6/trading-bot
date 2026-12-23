"""The ONE final candidate of direction 2, learning_trees_4h: trees, 4 hours, set A, 25 research coins, exactly walk.py's (its header holds every setting and the trading rule). Nothing is chosen here.
  VENV_PYTHON final.py dry     the same code on the years to 2021: must give the figures already known (this proves the script; it reads nothing after 2021 and fetches nothing)
  VENV_PYTHON final.py probe   the mark price's fetch, tested by COUNTING candles on 3 coins: no price is shown, kept or used
  VENV_PYTHON final.py fetch   what the reading needs, put on disk beforehand: Binance hours and the mark price to 2026-08-31; prints dates and COUNTS only, no price is shown or used (allowed by the study session, 2026-12-24)
  VENV_PYTHON final.py read    ONCE, only after the checker has rebuilt it to 2021 AND the study session has said yes: 2022-01-01 to 2026-08-31 -> fast/final_reads/learning_trees_4h.json, tables/final.json
Signals from Binance spot's hours (as to 2021; a coin Binance no longer lists has no signal, so no position); a new model every 3 months goes on, taught on all the hours before it.
JUDGED ON TWO, in the one run (rule 16): Kraken Futures' MARK price (made from quotes; from 2022-03, each coin from its first mark hour) and Binance's closes (the source it was chosen on).
WRITTEN BEFORE: it holds only if BOTH give a Sharpe of at least 0.5 at 9.5 bps a side with funding, and BOTH still earn (Sharpe above 0) one hour late.
BESIDE, deciding nothing: 12, 15, 20 bps; Kraken's last trades; Kraken's first trade AFTER the signal, no fill in an hour without a trade, those hours counted; the same trees without volumes (`fed` in had.py)
given signals made from Kraken's own hours, filled at the mark.
EXPECTED: much less than to 2021 (more bots, tighter markets): Sharpe 0.5 to 1.5, weaker in 2025 and 2026. Under 0.5: the bet has died or never was, and direction 2 steps back.
Why this can't leak: walk.py's reasons; every position is made before a price is judged; days after 2026-08-31 are cut or not asked for."""
import json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import get_context
import pandas as pd
import walk as W, fast, signals as S, figures as G
NAME = "learning_trees_4h"; LAST = pd.Timestamp("2026-08-31 23:00"); COSTS = (9.5, 12, 15, 20)
def fetch():
    import io, zipfile, fetch_hours as F
    out = S.CACHE / "hours_final"; out.mkdir(exist_ok=True)
    def month(k):
        z = zipfile.ZipFile(io.BytesIO(F.fb.get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); ms = d[0].where(d[0] < 1e14, d[0] // 1000)
        return pd.DataFrame({"open": d[1], "high": d[2], "low": d[3], "close": d[4], "value": d[7], "trades": d[8], "taker": d[10]}).set_axis(pd.to_datetime(ms.astype("int64"), unit="ms").dt.floor("h"))
    with ThreadPoolExecutor(24) as ex:
        for c in fast.COINS:
            assert c not in F.FINAL4; ks = [k for k in F.fb.ls(f"data/spot/monthly/klines/{c}USDT/1h/") if k.endswith(".zip") and "2022-01" <= k[-11:-4] <= "2026-08"]; old = S.CACHE / "hours" / f"{c}.pkl"; p = ([pd.read_pickle(old)] if old.exists() else []) + list(ex.map(month, ks))
            if p: d = pd.concat(p).sort_index(); d = d[~d.index.duplicated()][:LAST]; d.to_pickle(out / f"{c}.pkl"); print(c, d.index[0], d.index[-1], len(d), flush=True)
def mark(c, a="2022-03-01", b=LAST + pd.Timedelta("1h")):
    """Kraken Futures' mark price, hours, closes; asked for by pieces of 60 days."""
    s = "XBT" if c == "BTC" else c; out = {}; a = pd.Timestamp(a)
    while a < b:
        e = min(a + pd.Timedelta("60D"), b); u = f"https://futures.kraken.com/api/charts/v1/mark/PF_{s}USD/1h?from={int(a.timestamp())}&to={int(e.timestamp()) - 1}"
        for i in range(4):
            try: d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()); break
            except Exception as x: err = x
        else: raise err
        assert not d.get("more_candles"), (c, a); out |= {k["time"]: float(k["close"]) for k in d["candles"]}; a = e
    return pd.Series(out).rename_axis("t").pipe(lambda x: x.set_axis(pd.to_datetime(x.index, unit="ms"))).sort_index()[:LAST]
def kraken_signals(p):     # as had.py's: Kraken's own hours, the 35 signals without volumes
    q = {k: p[k] for k in ("open", "high", "low", "close")}; q["value"] = p["volume"] * p["close"]; q["trades"] = q["taker"] = q["value"] * float("nan"); q = {k: v.loc[:, p["close"].notna().any()] for k, v in q.items()}; return S.build(None, p=q)
def part(a):
    who, q = a; k, X, b, t = JOBS[who]; s, w, *_ = W.walk("trees", 4, X, b, b["close"], teach=t, quarters=q); z = slice(q[0], q[-1] - pd.Timedelta("1h")); return who, s[z], w[z]
if __name__ == "__main__":
    what = sys.argv[1]; assert what in ("dry", "probe", "fetch", "read"); dry = what == "dry"
    if what == "probe":
        for c in ("BTC", "ADA", "SUI"): m = mark(c, "2026-04-01", pd.Timestamp("2026-08-31")); print(c, len(m), "candles of", 24 * 152); sys.exit() if c == "SUI" else None
    MK = S.CACHE / "hours_final" / "mark.pkl.gz"
    if what == "fetch":
        if not all((S.CACHE / "hours_final" / f"{c}.pkl").exists() for c in fast.COINS): fetch()
        with ThreadPoolExecutor(6) as ex: m = dict(zip(fast.COINS, ex.map(mark, fast.COINS)))
        pd.DataFrame(m).asfreq("h").to_pickle(MK); print("\nmark price: hours, first, last"); [print(c, len(v), v.index[0] if len(v) else "", v.index[-1] if len(v) else "") for c, v in m.items()]; sys.exit()
    if not dry: assert MK.exists(), "final.py fetch first"; M = pd.read_pickle(MK)
    X, base = S.build(fast.COINS) if dry else S.build(fast.COINS, LAST, S.load(fast.COINS, LAST, "hours_final")); Q = W.Q if dry else pd.date_range("2022-01-01", "2026-10-01", freq="QS"); ix = base["close"].index
    px = fast.panel("1h", final=None if dry else NAME); Xk, bk = kraken_signals(px); same = [k for k in X if k not in ("volume1", "takers1", "volume24", "takers24", "trade size")]; join = lambda x, y: pd.concat([x, y.reindex(ix).add_prefix("k.")], axis=1); bb = {k: join(base[k], bk[k]) for k in base}; teach = bb["close"].notna(); teach[[c for c in teach if c.startswith("k.")]] = False
    JOBS = {"candidate": ("", X, base, None), "Kraken's own hours": ("", {k: join(X[k], Xk[k]) for k in same}, bb, teach)}; jobs = [(w, Q[i:i + 2]) for w in JOBS for i in range(len(Q) - 1)]
    with get_context("fork").Pool(3) as pool: got = pool.map(part, jobs, chunksize=1)
    def pos(who, b, age): s, w = (pd.concat([g[j] for g in got if g[0] == who]).reindex(ix) for j in (1, 2)); s, w = (z[[c for c in z if c.startswith("k.")]].rename(columns=lambda c: c[2:]) if who != "candidate" else z for z in (s, w)); return W.rule((s * w * b["s"].reindex(ix) * 2).where(b["age"].reindex(ix) >= age))
    P, own = pos("candidate", base, 2160), pos("Kraken's own hours", bk, 720); a = "2018-04-01" if dry else "2017"; frm = {"bar": "1h", "from": px["from"], "read": px["read"]}; K = px["close"][a:]; no = K.isna() | (px["volume"][a:] <= 0); at = {"Binance, closes": base["close"].where(base["age"] >= 2160)[a:], "Kraken, last trades": K, "Kraken, first trade after": G.first_trade({**px, "open": px["open"].where(px["volume"] > 0)})[a:]}
    if not dry: at = {"Kraken Futures, mark": M} | at
    out = {f"candidate | {k}": G.figures(P, {**frm, "close": v}, COSTS) for k, v in at.items()}; k = "Kraken, last trades" if dry else "Kraken Futures, mark"; out[f"Kraken's own hours | {k}"] = G.figures(own, {**frm, "close": at[k]}, COSTS); y = no if dry else no[fast.FIRST:]; al = K.ffill().notna().reindex(y.index); out["Kraken: hours without a trade, of 100, by year"] = {int(n): round(100 * float((v & al.loc[v.index]).sum().sum() / max(al.loc[v.index].sum().sum(), 1)), 1) for n, v in y.groupby(y.index.year)}
    if not dry: two = [out["candidate | Kraken Futures, mark"], out["candidate | Binance, closes"]]; out["HOLDS"] = all(x["9.5 bps"] >= .5 and x["9.5 bps, late"] > 0 for x in two)
    R = json.dumps(out, indent=1); print(R); (W.RES / f"final{'_dry' if dry else ''}.json").write_text(R + "\n")
    for k, n in (("Kraken Futures, mark", "mark"), ("Kraken, last trades", "kraken"), ("Binance, closes", "binance")):
        if k in at: h, r, g, c, f, t, m = fast.run(P, {**frm, "close": at[k]}); (g - c - f).sum(axis=1).div(m).fillna(0).resample("D").sum().rename("after_costs").to_csv(W.RES / f"trees_4h_{n}_daily{'_to_2021' if dry else '_final'}.csv.gz", float_format="%.6g")
