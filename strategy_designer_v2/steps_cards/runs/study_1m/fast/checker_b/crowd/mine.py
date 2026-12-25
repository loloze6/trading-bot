"""Checker B: pair_crowd_120 by my own code, 2022-2024 only (PLAN.md, written first).   VENV_PYTHON -W ignore mine.py primary | more
Row = the hour that STARTS at t; the position of row t is decided at t, from prices closed at t and account figures stamped t - 70 to t - 10 minutes, on a list of coins made of full days before t's day: nothing later is read."""
import json, sys; from functools import lru_cache
import numpy as np, pandas as pd
import base
H, FIRST = base.HOURS, base.FIRST; OUR = [f"{c}USDT" for c in "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE SUI LDO ONDO TAO 1000PEPE".split()]
@lru_cache
def ratio(col=4, late=0):
    """hour x coin: the accounts' long/short ratio last stamped 10 to 70 minutes before the hour (`late`: read that many hours after)."""
    f = base.D / f"ratio_{col}.pkl"
    if f.exists(): x = pd.read_pickle(f)
    else:
        need = base.need(); q = H.astype("datetime64[ns]").astype("int64").to_numpy() // 10**9; x = {}
        for c, days in need.items():
            a = [np.load(base.D / "m" / f"{c}-{d}.npy") for d in days]; a = np.concatenate([b for b in a if len(b)] or [np.zeros((0, 6))]); a = a[np.isfinite(a[:, col])]; a = a[np.argsort(a[:, 0], kind="stable")]
            if not len(a): continue
            i = np.searchsorted(a[:, 0], q - 600, side="right") - 1; ok = (i >= 0) & (q - a[i, 0] <= 4200); x[c] = np.where(ok, a[i, col], np.nan)
        x = pd.DataFrame(x, H); x.to_pickle(f)
    return x.shift(late)
def zed(x, days=30, least=20): r = x.rolling(days * 24, min_periods=least * 24); return (x - r.mean()) / r.std().replace(0, np.nan)
def member(n=25, days=30): return base.lists(n, days).reindex(H.normalize()).set_axis(H).fillna(False).astype(bool)
def sides(z, least=9):
    """each hour: + 1/2k on the k = n // 3 lowest z, - 1/2k on the k highest."""
    n = z.notna().sum(axis=1); k = (n // 3).where(n >= least, 0); lo, hi = z.rank(axis=1, method="first"), z.rank(axis=1, method="first", ascending=False); u = (.5 / k.replace(0, np.nan))
    return (lo.le(k, axis=0).astype(float) - hi.le(k, axis=0).astype(float)).mul(u, axis=0).fillna(0)
@lru_cache
def funding():
    out = {}
    for f in (base.D / "f").glob("*.npy"): a = np.load(f); c = f.stem[:-8]; out.setdefault(c, []).append(a)
    X = {}
    for c, a in out.items():
        a = np.concatenate(a)
        if len(a): t = pd.to_datetime(a[:, 0].astype("int64"), unit="ms").round("h") - pd.Timedelta("1h"); X[c] = pd.Series(a[:, 2], t).groupby(level=0).sum().reindex(H)      # paid by who held in the hour that ends there
    return pd.DataFrame(X)
def judge(w, late=0, cost=9.5e-4, honest=True, drift=False, out=()):
    k = base.klines(); C = k["close"]; w = w.reindex(columns=C.columns).fillna(0).shift(late).fillna(0); w[[c for c in out if c in w]] = 0.
    cols = w.columns[(w != 0).any()]; w, C = w[cols], C[cols]; live = C.ffill().notna() & C[::-1].ffill()[::-1].notna(); w = w.where(live, 0); P = C.ffill(); r = P.pct_change(fill_method=None).where(live).fillna(0)
    T = w.diff().fillna(w); g = w * r; t = T.abs(); keep = (w - (w.shift(1) * (1 + r.shift(1))).fillna(0))
    if honest:
        wild = (k["high"][cols] / k["low"][cols] > 1.25) & live; v = P / k["vwap"][cols] - 1; g = g.mask(wild, (w - keep) * r + keep * v); t = t.mask(wild, keep.abs())
    if drift: t = keep.abs()
    f = w * funding().reindex(columns=cols).fillna(0); a = slice(FIRST, None); d = pd.DataFrame({"gain": g[a].sum(axis=1), "cost": cost * t[a].sum(axis=1), "funding": f[a].sum(axis=1), "traded": t[a].sum(axis=1), "gross": w[a].abs().sum(axis=1)}); by = (g - cost * t - f)[a]
    d = d.groupby(d.index.normalize()).agg({"gain": "sum", "cost": "sum", "funding": "sum", "traded": "sum", "gross": "mean"}); d["net"] = d.gain - d.cost - d.funding; assert len(d) == 1096; return d, by
def say(d):
    x = d.net; s = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 3); b = x.sort_values()[:-20]
    return {"t": round(float(x.mean() / x.std() * len(x) ** .5), 3), "sharpe": s(x), "2022": s(x["2022"]), "2023": s(x["2023"]), "2024": s(x["2024"]), "sum %": round(100 * x.sum(), 1), "before costs %": round(100 * d.gain.sum(), 1), "costs %": round(100 * d.cost.sum(), 1), "funding paid %": round(100 * d.funding.sum(), 1), "traded a day": round(d.traded.mean(), 4), "net bps a dollar traded": round(1e4 * x.sum() / d.traded.sum(), 1), "without its 20 best days": s(b)}
def book(hours=120, n=25, vol=30, days=30, least=20, log=False, late=0, ordinary=False, coins=None):
    q = ratio(4, late); s = np.log(q) if log else q / (1 + q); z = zed(s, days, least); m = member(n, vol) if coins is None else base.klines()["close"].shift(1).notna()[coins]; z = z.reindex(columns=m.columns).where(m)
    if ordinary: p = zed(base.klines()["close"].ffill(limit=2).shift(1), days, least); z = z.where(p.reindex(columns=z.columns).abs() < 1)
    side = sides(z); return side.rolling(hours, min_periods=1).sum() / hours, z
if __name__ == "__main__":
    w, z = book(); c = z[FIRST:].notna().sum(axis=1); m = member()[FIRST:]; print("listed coins with a figure, by year:", c.groupby(c.index.year).mean().round(1).to_dict(), "fewest", int(c.min()), "| hours without a rank", int((c < 9).sum())); miss = (m & z[FIRST:].reindex(columns=m.columns).isna()).sum(); print("listed hours without a figure:", miss[miss > 500].to_dict())
    d, by = judge(w); d.net.to_csv("daily_mine.csv", float_format="%.8f"); print("PRIMARY", json.dumps(say(d)))
    for name, a in {"one hour late": {"late": 1}}.items(): print(name, json.dumps(say(judge(w, **a)[0])))
    o, _ = book(ordinary=True); print("ordinary coins only", json.dumps(say(judge(o)[0])))
