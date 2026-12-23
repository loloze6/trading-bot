"""Wave 1: does the gap between the perpetual and spot, or its funding, say where the price goes in the next 4 or 24 hours?
  VENV_PYTHON wave1.py [NAME ...]     -> wave1.json (every variant, failures included); the data first: fetch.py

THE RULES, written and committed before any result (2026-12-24):
- Prices judged: fast.panel("1h"), the 25 research coins, to 2021-12-31. Decided at an hour's end, earned from the next hour; one hour late beside it.
- A signal x becomes z = (x - its average of the last 30 days) / its swing over them (720 hours, 480 at least), the last hour included.
- EXTREME signals: |z| over 2 gives a full position, kept until H hours after the last extreme hour (the newest extreme decides the way). H = 4 and 24.
- RANKED signals (between coins, at least 5 coins with a value): rank minus the middle rank, scaled to -1..1, averaged over the last H hours. H = 4 and 24.
- Each is run both ways. "crowd loses" = against the gap; "crowd is right" = with it. The way expected is written beside each; the other counts as a variant too.
    name        x                                                                               on            from      expected
    own         the coin's Binance premium index (hour's average of open, high, low, close)     that coin     2020-02   crowd loses
    rush        own's change over 4 hours                                                       that coin     2020-02   crowd is right (it is in a hurry)
    forced      own, only when the price moved the same way over 4 hours with |z| over 2 too    that coin     2020-02   crowd loses (forced closures)
    all         the average of own's z over the coins                                           every coin    2020-02   crowd loses
    ranked      own's average of 24 hours, between coins                                        ranked        2020-02   crowd loses (long the cheap, short the dear)
    fund        the last 24 hours of Binance funding (3 payments), between coins                ranked        2020-02   crowd loses, and is paid the funding
    deribit     Deribit BTC perpetual against its index, hour's close (*)                       every coin    2018-09   crowd loses
    derifund    Deribit BTC funding of the last 8 hours                                         every coin    2019-06   crowd loses
    us          Coinbase BTC against Kraken BTC, average of 4 hours                             every coin    2017-02   crowd is right (US buyers lead)
    korea       Upbit BTC in won against Kraken BTC, average of 4 hours (won rate 7 days old)   every coin    2017-11   crowd loses
    lend        Bitfinex's 2-day dollar lending rate, average of 24 hours                       every coin    2016-10   crowd loses (borrowed longs)
  (*) Deribit's index is served from 2019-04-30; before it, Coinbase BTC's close stands in (seen in check_data.py, before any result).
- 11 signals x 2 lengths x 2 ways = 44 variants: THE BAR IS t 3.3 after costs, still earning one hour late, Sharpe above 0 in 3 of the 4 years 2018 to 2021.
- Signals from 2020 (own, rush, forced, all, ranked, fund) hold 2 of those 4 years only: as written they CANNOT pass (c). One that reaches (a) and (b) with 2020 and
  2021 above 0 is "to be confirmed on 2018 and 2019" by the same rule on Deribit's BTC and ETH, and goes to the study session as a question, not as a pass.
- WRONG if no variant passes. Then: what was the gain before costs, at which length, and is the fee or the signal at fault?

Why this can't leak: every row is stamped at its hour's start and complete at its end; the 30-day average ends at the deciding hour; funding is read at its payment's
time; the won's rate is 7 days old; fast.py shifts one hour more before earning. Coinbase's candle is served 5 minutes late (its trades are not): "one hour late" covers it.
A trap: Kraken's last trade can be old, so another market's gap to it "predicts" its catching up. us and korea use Kraken BTC only (its most traded pair), averaged over 4
hours; whatever passes is judged again on Binance's spot closes."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import fast
load = lambda n: pd.read_pickle(f"/root/premium_cache/{n}.pkl")
def z(x, n=720, m=480): r = x.rolling(n, min_periods=m); return (x - r.mean()) / r.std().replace(0, np.nan)
def extreme(q, H, k=2): return np.sign(q).where(q.abs() > k).ffill(limit=H - 1).fillna(0) if H > 1 else np.sign(q).where(q.abs() > k).fillna(0)
def ranked(x, H): n = x.notna().sum(axis=1); r = x.rank(axis=1); w = r.sub((n + 1) / 2, axis=0).div((n - 1) / 2, axis=0).where(n >= 5); return w.fillna(0).rolling(H, min_periods=1).mean()
def signals(px):
    C = px["close"]; ix, co = C.index, C.columns; b = load("binance"); d = load("deribit"); bf = load("bitfinex")["close"]; up = load("upbit"); cb = load("coinbase")["close"]
    P = sum(b["premium", k] for k in ("open", "high", "low", "close")) / 4; P = P.reindex(index=ix, columns=co)
    every = lambda s: pd.DataFrame(np.repeat(s.reindex(ix).to_numpy()[:, None], len(co), 1), ix, co).where(C.notna())
    r4 = z(C.ffill().pct_change(4, fill_method=None)); zp = z(P); K = C.BTC.ffill()
    won = up["won"].copy(); won.index = won.index + pd.Timedelta("7D"); won = won.reindex(ix, method="ffill")
    F = {}
    for c in co:
        f = fast.cs.LOCAL / f"krakenfutures_{c}USD_funding_1h.csv"
        if f.exists():      # a rate PER HOUR on a row every 8 hours (README 3.3b): x 8 = the payment made at the row's stamp T. T is an hour's end, so it is read by the hour starting at T - 1 h
            x = pd.read_csv(f); t = pd.to_datetime(x.timestamp, utc=True, format="ISO8601").dt.tz_localize(None).dt.round("h"); x = pd.Series(x.funding_rate.to_numpy(float) * 8, t - pd.Timedelta("1h")); x = x[:fast.CHOOSE]; x = x[~x.index.duplicated()]
            if len(x) > 3: F[c] = x.rolling(3).sum().reindex(ix).ffill(limit=8)
    F = pd.DataFrame(F).reindex(index=ix, columns=co)
    return {"own": ("x", zp, -1), "rush": ("x", z(P - P.shift(4)), 1), "forced": ("x", zp.where((np.sign(zp) == np.sign(r4)) & (r4.abs() > 2)), -1),
        "all": ("x", every(z(zp.mean(axis=1).where(zp.notna().sum(axis=1) >= 3))), -1), "ranked": ("r", P.rolling(24, min_periods=20).mean(), -1), "fund": ("r", F, -1),
        "deribit": ("x", every(z(d["close"].BTC / d["index"].BTC.fillna(cb.BTC) - 1)), -1), "derifund": ("x", every(z(d["funding"].BTC.rolling(8).sum())), -1),
        "us": ("x", every(z((cb.BTC.reindex(ix) / K - 1).rolling(4).mean())), 1), "korea": ("x", every(z((up["close"].BTC.reindex(ix) / won / K - 1).rolling(4).mean())), -1),
        "lend": ("x", every(z(bf.lend2.reindex(ix).ffill(limit=24).rolling(24).mean())), -1)}
def line(o):
    a, l = o.get("as decided"), o.get("1 bar late")
    if not a: return {"no trade": True}
    return {"t": a["t"], "sharpe": a["sharpe"], "before costs": a["sharpe before costs"], "right": a["right, of 100"], "right on the largest": a["right on the 20 % largest"], "gain a trade": a["gain a trade before costs, bps of its size"], "after": a["after costs"],
        "a dollar traded": a["earned per dollar traded, bps (cost 9.5)"], "trades a day": a["trades a day"], "years": a["sharpe by year"], "late: t": l["t"], "late: a dollar traded": l["earned per dollar traded, bps (cost 9.5)"], "beside the bot": a.get("beside the bot")}
def table(R):
    for k, v in sorted(R.items(), key=lambda x: -(x[1].get("t") or -99)): print(f"{k:28}", " ".join(f"{a}={v[a]}" for a in ("t", "sharpe", "before costs", "right", "gain a trade", "after", "a dollar traded", "trades a day", "late: t") if a in v), v.get("years"), flush=True)
def go(S, px, out, holds=(4, 24)):
    from concurrent.futures import ProcessPoolExecutor
    J = [(f"{n} {H}h {'against' if w < 0 else 'with'}{' *' if w == e else ''}", kind, x, H, w) for n, (kind, x, e) in S.items() for H in holds for w in (-1, 1)]
    global PX; PX = px
    with ProcessPoolExecutor(4) as ex: R = dict(ex.map(one, J))
    f = HERE / out; old = json.loads(f.read_text()) if f.exists() else {}; old.update(R); f.write_text(json.dumps(old, indent=0) + "\n"); table(R); return R
def one(j): n, kind, x, H, w = j; pos = w * (extreme(x, H) if kind == "x" else ranked(x, H)); return n, line(fast.judge(pos, PX, n, save=False, verbose=False))
if __name__ == "__main__":
    px = fast.panel("1h"); S = signals(px); S = {k: v for k, v in S.items() if not sys.argv[1:] or k in sys.argv[1:]}
    for k, (_, x, _) in S.items(): print(k, "from", x.dropna(how="all").index[0], "coins", int(x.notna().any().sum()), "extreme hours %", round(100 * float((x.abs() > 2).sum().sum() / max(x.notna().sum().sum(), 1)), 1))
    go(S, px, "wave1.json")
