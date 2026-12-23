"""Checker C, candidate 2 rebuilt from the words, from one-minute candles; the authors' code not opened.
  c_twins.py panel     -> /root/m1/hours.npz: hourly close, traded value, price step of every pair
Choices the words leave open, taken before any result: "the past" for the distances = the 90 days before the 1st of the month, hourly closes, each divided
by its first one, squared differences summed; most traded = the USDT traded over the last 30 of those days, among pairs with candles in all of
the 90 days' first and last day; twins picked among the 50; usual gap = standard deviation of the last 720 hourly values of the gap; a case is new if none
of the 24 hours before was beyond 3; price step from the last month before the 1st, over the price then.
Why this can't leak: lists, twins and usual gaps use candles closed before the decision; the purchase is at the open of a LATER minute."""
import numpy as np, pandas as pd, glob, sys, os
from concurrent.futures import ProcessPoolExecutor
D = "/root/m1/"; A = int(np.datetime64("2017-08-17T00:00", "m").astype(int)); END = int(np.datetime64("2022-01-01T00:00", "m").astype(int)); NH = (END - A) // 60
FINAL = {"ICPUSDT", "CVXUSDT", "QNTUSDT", "MANAUSDT"}
def hours(f):
    z = np.load(f); t = z["t"]; ok = (t >= A) & (t < END); t = t[ok]; h = (t - A) // 60; c = np.full(NH, np.nan); v = np.zeros(NH); k = np.full(NH, np.nan)
    c[h] = z["c"][ok]; k[h] = z["tick"][ok]; np.add.at(v, h, z["v"][ok].astype(float)); return os.path.basename(f)[:-4], c, v, k   # candles are in time order: the last of the hour stays
def panel():
    fs = [f for f in sorted(glob.glob(D + "*USDT.npz")) if os.path.basename(f)[:-4] not in FINAL]
    with ProcessPoolExecutor(3) as ex: r = list(ex.map(hours, fs))
    np.savez(D + "hours.npz", names=[q[0] for q in r], c=np.array([q[1] for q in r]).T, v=np.array([q[2] for q in r]).T, k=np.array([q[3] for q in r]).T); print(len(r), "pairs")
def load():
    z = np.load(D + "hours.npz"); return list(z["names"]), z["c"], z["v"], z["k"]
def cases(names, c, v, k, top=(0, 50), learn=90, K=3., step=5e-4, ntwin=5, pool=None, rng=None, own=False, back=24, vol=30):
    """Every case: hour index (decision at its close), pair, side (+1 buy), gap in usual gaps."""
    cf = pd.DataFrame(c).ffill(limit=24).to_numpy(); r24 = np.full_like(cf, np.nan); r24[back:] = cf[back:] / cf[:-back] - 1; out = []
    for m in pd.date_range("2017-10-01", "2021-12-01", freq="MS"):
        s = int((np.datetime64(m, "m").astype(int) - A) // 60); e = min(NH, int((np.datetime64(m + pd.offsets.MonthBegin(1), "m").astype(int) - A) // 60)); b = max(0, s - learn * 24)
        if s - b < 24 * 30: continue
        full = np.isfinite(c[b:b + 24]).any(0) & np.isfinite(c[s - 24:s]).any(0) if s - learn * 24 >= 0 else np.isfinite(c[s - 24:s]).any(0) & np.isfinite(c[b:b + 24]).any(0)
        val = np.where(full, np.nansum(v[s - vol * 24:s], 0), -1); order = [j for j in np.argsort(-val) if val[j] > 0]
        if pool is not None: order = [j for j in order if names[j] in pool]
        U = order[top[0]:top[1]]
        if len(U) < ntwin + 1: continue
        p = pd.DataFrame(c[b:s, U]).ffill().bfill().to_numpy(); p = p / p[0]; w0 = max(0, s - 24 * 31 - 720)
        for a, j in enumerate(U):
            if k[s - 24:s, j][np.isfinite(k[s - 24:s, j])][-1] / cf[s - 1, j] > step: continue
            if own: g = r24[w0:e, j]
            else:
                d = ((p - p[:, [a]]) ** 2).sum(0); d[a] = np.inf
                tw = [U[q] for q in (np.argsort(d)[:ntwin] if rng is None else rng.choice([q for q in range(len(U)) if q != a], ntwin, replace=False))]
                g = r24[w0:e, j] - np.nanmean(r24[w0:e][:, tw], 1)
            u = pd.Series(g).rolling(720, min_periods=360).std().to_numpy(); z = g / u; big = np.abs(z) >= K
            prev = pd.Series(big.astype(float)).shift(1).rolling(24, min_periods=1).max().fillna(0).to_numpy() > 0
            for q in np.nonzero(big & ~prev)[0]:
                if q + w0 >= s - 1 and q + w0 < e - 1: out.append((q + w0, j, -np.sign(g[q]), z[q]))   # the close at 00:00 of the 1st is the new month's
    return pd.DataFrame(out, columns=["h", "j", "side", "z"])
_Z = {}
def minute_prices(names, E, offs):
    """Open of the first minute traded at or after decision + off minutes (nothing within 60: the last close before)."""
    R = np.full((len(E), len(offs)), np.nan)
    for j, x in E.groupby("j"):
        z = _Z.get(j) or np.load(D + names[j] + ".npz"); t, o, c = z["t"], z["o"], z["c"]
        for n, off in enumerate(offs):
            at = A + (x.h.to_numpy() + 1) * 60 + off; i = np.searchsorted(t, at); ok = (i < len(t)); ii = np.minimum(i, len(t) - 1); near = ok & (t[ii] - at < 60)
            R[E.index.get_indexer(x.index), n] = np.where(near, o[ii], c[np.maximum(i - 1, 0)])
    return R
def judge(names, E, px, cost=9.5e-4, start="2017-12-01", fund=True):
    """px: (in, out). One size a bet; a day's gain is booked on the day of the decision."""
    net = E.side.to_numpy() * (px[:, 1] / px[:, 0] - 1) - 2 * cost
    if fund: net = net - E.side.to_numpy() * np.where((E.h.to_numpy() + 1) % 8 == 7, 1e-4, 0)   # the 8-hour payment falls inside the hour held: 0.01 %, paid by a purchase
    d = pd.to_datetime((A + (E.h + 1) * 60) * 60, unit="s").dt.normalize(); y = pd.Series(net).groupby(d.to_numpy()).sum().reindex(pd.date_range(start, "2021-12-31"), fill_value=0.0); return y, net
def say(tag, y, net, E):
    s = lambda q: q.mean() / q.std() * 365 ** .5 if q.std() > 0 else 0
    print(f"{tag:38s} t {y.mean()/y.std()*len(y)**.5:5.2f} Sharpe {s(y):5.2f} bets {len(E):5d}, {len(E)/len(y):.2f} a day, won {100*(net>0).mean():.0f}, {1e4*net.mean():5.1f} bps; years " + " ".join(f"{s(y[str(a)]):.1f}" for a in range(2018, 2022)), flush=True)
if __name__ == "__main__":
    if sys.argv[1] == "panel": panel()
