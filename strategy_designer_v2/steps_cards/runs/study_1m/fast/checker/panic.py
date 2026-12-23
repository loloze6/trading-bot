"""crowd's panic_worst15, rebuilt from its words before their code was opened; own Binance 15-minute candles, days to 2021-12-31.  CACHE=DIR VENV_PYTHON panic.py -> panic.json
Words: when the average coin has fallen 3 of its usual swings (past 30 days) over 4 hours, long the coins that fell most against their own swing, short those that fell
least (ranks, -1 to 1), ranked again at each such bar, held 24 hours after the last one. 9.5 bps, funding, equal money a coin over the coins open.
Two readings of "the average coin": index = the coins' average return, against that average's own swing; mean = the average of each coin's fall in its own swings.
Why this can't leak: swings and ranks use closed bars; a position decided at a close earns from the next bar; nothing after 2021 is loaded."""
import json, os, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from my_judge import COINS, funding
D = Path(os.environ["CACHE"]) / "15m"; BARS = 96
def load(col="close", first_days=0):
    X = {}
    for c in COINS:
        f = D / f"{c}.pkl"
        if f.exists(): s = pd.read_pickle(f)[col]; X[c] = s[s.index[0] + pd.Timedelta(days=first_days):]
    X = pd.DataFrame(X); assert X.index[-1] < pd.Timestamp("2022-01-01"); return X.reindex(pd.date_range(X.index[0], X.index[-1], freq="15min"))
def signal(C, how="index", k=3.0, hours=4, hold=24, days=30, least=0.8, few=2, side=0):
    r = C / C.shift(1) - 1; n = days * BARS; q = hours * 4; sw = r.rolling(n, min_periods=int(n * least)).std(); z = (C / C.shift(q) - 1) / (sw * q ** .5)
    if how == "index": m = r.mean(axis=1); I = np.log1p(m.fillna(0)).cumsum(); a = np.expm1(I - I.shift(q)) / (m.rolling(n, min_periods=int(n * least)).std() * q ** .5)
    else: a = z.mean(axis=1)
    on = (a <= -k) & (z.notna().sum(axis=1) >= few); R = z.where(on, axis=0).rank(axis=1); N = R.notna().sum(axis=1); w = -(2 * (R.sub(1)).div(N - 1, axis=0) - 1)
    if side: w = w.where(np.sign(w) == side, 0).where(R.notna())
    w = w.fillna(0).where(on, axis=0); w = w.ffill(limit=hold * 4).fillna(0); return w, on
_F = {}
def pay(w, C, late=0, cost=9.5e-4, parts=False):
    live = C.ffill().notna() & C[::-1].ffill()[::-1].notna(); n = live.sum(axis=1).replace(0, np.nan); seen = C.notna(); p = w.shift(late).fillna(0).where(seen).ffill().fillna(0).where(live, 0); h = p.shift(1).fillna(0); r = (C.ffill() / C.ffill().shift(1) - 1).where(live).fillna(0)
    if not len(_F):
        for c in C: _F[c] = funding(c)
    day = C.index.normalize().strftime("%Y-%m-%d"); u = {c: pd.Series(day).map(dict(_F[c])).to_numpy(float) for c in C}; F = pd.DataFrame(u, C.index); F = F.fillna((h > 0) * .000237) / 96
    x = (h * r - h.diff().abs().fillna(0) * cost - h * F).div(n, axis=0); return x if parts else x.sum(axis=1)
def t(d): return round(float(d.mean() / d.std() * len(d) ** .5), 2)
def sh(d): return round(float(d.mean() / d.std() * 365 ** .5), 2)
def daily(x, w): d = x.resample("D").sum(); on = w.abs().sum(axis=1).resample("D").sum() > 0; return d[on.idxmax():]
def show(w, C, **kw):
    d = daily(pay(w, C, **kw), w); return {"days": len(d), "t": t(d), "sharpe": sh(d), "by year": {int(y): sh(g) for y, g in d.groupby(d.index.year) if g.std() > 0}}
if __name__ == "__main__":
    C = load(); out = {}
    for how in ("index", "mean"):
        for few in (2, 6):
            w, on = signal(C, how, few=few); o = show(w, C); o["15 min late"] = show(w, C, late=1)["sharpe"]; o["panic bars"] = int(on.sum()); o["days held"] = int((w.abs().sum(axis=1).resample("D").sum() > 0).sum()); out[f"{how}, {few} coins at least"] = o; print(how, few, o, flush=True)
    Path(__file__).with_name("panic_words.json").write_text(json.dumps(out, indent=1) + "\n")
