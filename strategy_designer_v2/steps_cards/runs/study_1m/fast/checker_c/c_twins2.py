"""Candidate 2 as the authors' code has it (read after my rebuild from the words gave t 1.7), written again: coins with a price step of 5 bps or less FIRST, then the 50 most traded;
coins priced by BTC pair x BTCUSDT before their USDT pair exists. Then the result split by the kind of pair the coin really traded on that day.
Why this can't leak: as c_twins.py; entries at the close of the hour, at the next quarter's open, or a quarter later."""
import sys
from c_btc import *
from c_twins import judge as _j, say
z = np.load(D + "q15.npz"); NAMES = list(z["names"]); CO, CC, VV, KD, TR = z["o"], z["c"], z["v"], z["kind"], z["trades"]; NHR = NQ // 4
H = CC[3::4].copy(); 
for q in (2, 1, 0): H = np.where(np.isfinite(H), H, CC[q::4])      # the hour's last trade
HV = VV.reshape(NHR, 4, -1).sum(1); HK = KD[3::4]; BTCH = pd.Series(H[:, NAMES.index("BTC")]).ffill().to_numpy()
P25 = set("BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE".split())
def cases(top=(0, 50), K=3., step=5e-4, kinds=(1, 2), rng=None, own=False, market=False, pool=None, L=24):
    F = np.log(pd.DataFrame(H).ffill(limit=3).to_numpy()); F = np.where(np.isin(HK, kinds), F, np.nan); r = np.full_like(F, np.nan); r[L:] = F[L:] - F[:-L]; r = np.where(np.abs(r) > np.log(4), np.nan, r); out = []
    lastd = F[23::24]
    for m in pd.date_range("2017-12-01", "2021-12-01", freq="MS"):
        at = lambda d: int((np.datetime64(d, "m").astype(int) - A) // 60); s, e = at(m), min(NHR, at(m + pd.offsets.MonthBegin(1))); b = at(m - pd.DateOffset(months=3)); b = b if b >= 0 else 0
        X = lastd[b // 24:s // 24]; good = (np.isfinite(X).mean(0) >= .95) & np.isfinite(X[0]) & np.isfinite(X[-1]); w = slice(s - 720, s); ok = []
        for j in np.nonzero(good)[0]:
            if pool is not None: 
                if NAMES[j] in pool: ok.append(j)
                continue
            x = H[w, j] / (BTCH[w] if HK[s - 1, j] == 2 else 1); x = x[np.isfinite(x) & (HK[w, j] == HK[s - 1, j])]
            if len(x) < 360: continue
            g = np.abs(np.diff(x)); g = g[g > np.median(x) * 3e-7]
            if len(g) and g.min() / np.median(x) <= step: ok.append(j)
        ok = sorted(ok, key=lambda j: -HV[w, j].sum())[top[0]:top[1]]
        if len(ok) < 6: continue
        x = pd.DataFrame(X[:, ok]).ffill().to_numpy(); x = x - x[0]; a0 = max(0, s - 768)
        for a, j in enumerate(ok):
            d = ((x - x[:, [a]]) ** 2).mean(0); d[a] = np.inf; o = [q for q in range(len(ok)) if q != a]
            tw = [ok[q] for q in (o if market else np.argsort(d)[:5] if rng is None else rng.choice(o, 5, replace=False))]; R = r[a0:e]
            g = R[:, j] - (0 if own else np.nanmean(R[:, tw], 1) if market else R[:, tw].mean(1)); u = pd.Series(g).rolling(720, min_periods=600).std().shift(1).to_numpy(); Z = g / u; side = np.where(np.abs(Z) >= K, -np.sign(Z), 0)
            for t in range(s - a0, e - a0):
                if side[t] and not (side[max(0, t - 24):t] == side[t]).any(): out.append((t + a0, j, side[t], Z[t], HK[t + a0, j], NAMES[j] in P25))
    return pd.DataFrame(out, columns="h j side z kind ours".split())
LAST = pd.DataFrame(CC).ffill().to_numpy()
def prices(E, how):
    q = (E.h.to_numpy() + 1) * 4; j = E.j.to_numpy(); q1 = np.minimum(q + 4, NQ - 1); op = np.where(np.isfinite(CO), CO, np.vstack([LAST[:1], LAST[:-1]])) if how == "open" else None
    return {"close": lambda: np.c_[LAST[q - 1, j], LAST[np.minimum(q + 3, NQ - 1), j]], "open": lambda: np.c_[op[q.clip(max=NQ - 1), j], op[q1, j]], "late": lambda: np.c_[LAST[q.clip(max=NQ - 1), j], LAST[q1, j]]}[how]()
def judge(E, px, cost=9.5e-4): return _j(None, E, px, cost)
def show(tag, E, hows=("close", "late")):
    for h in hows:
        if len(E): y, net = judge(E, prices(E, h)); say(f"{tag}, {h}", y, net, E)
if __name__ == "__main__":
    E = cases(); E.to_pickle(D + "E_h.pkl"); show("h as the authors have it", E, ("close", "open", "late")); B = E.kind == 2
    print(f"   bets on a BTC pair {B.mean():.2f}; by year:", {y: round(float(g.mean()), 2) for y, g in B.groupby(((A + (E.h + 1) * 60) // 1440).map(lambda d: pd.Timestamp(d, unit='D').year))})
    show("  its bets on BTC pairs", E[B]); show("  its bets on USDT pairs", E[~B], ("close", "open", "late")); show("USDT pairs only, from the list on", cases(kinds=(1,)), ("close", "open", "late"))
    J = cases(top=(50, 100)); show("j ranks 51-100", J); show("  j on BTC pairs", J[J.kind == 2]); show("  j on USDT pairs", J[J.kind == 1]); J1 = cases(top=(50, 100), kinds=(1,)); show("j, USDT only from the list on", J1)
