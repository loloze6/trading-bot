"""Direction 29, depth: does the order book say where the price goes in the next hours or days? The measure, no rule.   VENV_PYTHON measure.py test | read      -> measure.json, measure.md
Written and committed before any link was computed (2026-12-24). Years 2023 and 2024 only (nothing later is on this disk). 25 research coins, each from the first day of its file.
THE FOUR SIGNALS: imbalance I = (money of buyers - money of sellers) / (sum), within 1 % and within 5 % of the price, average of the past hour's rows (at least 30, else no signal); its LEVEL, and its CHANGE over a day (I now - I 24 h ago).
  Coins have their own habit (more buyers' money always): the level is taken less the coin's own average of the 30 days before.
KNOWN WHEN (why this can't leak): a row counts as known one minute after its stamp (fetch.py; the stamps were checked against prices: right to the minute). Decided at H, bought at H + 1 minute. Every average, swing and habit uses past hours only.
WHAT FOLLOWS: the price from H + 1 minute to H + h + 1 minute, h = 1, 4, 24, 120 hours, over the coin's own past swing (30 days, hourly, x root h). Binance futures' prices.
TWO VIEWS: (A) BARE: signal over its own past deviation (30 days), held within 3, all coins and hours together: the link with what follows.
  (B) WHAT IS LEFT: the market taken out (each hour, less the average of the coins, in the signal and in what follows), then the coin's own last moves (1, 4, 24, 120 hours, over the same swing, market out) taken out of the signal by one
  regression for all hours. This regression sees the whole two years: allowed for a measure, never for a rule.
LINK = correlation. ERROR: whole blocks of days drawn again (blocks of max(2 days, 2 x h), 500 times). A LINK COUNTS if it is 3 errors from 0 in view B AND has the same sign in 2023 and in 2024. 16 cells a view: at 2 errors, about one by luck.
IN MONEY (view B's): each hour, the fifth of coins with the highest left-over signal less the fifth with the lowest, next h hours, bps a side (half the gap), before costs; to be set beside 9.5 bps a side paid twice (in and out): 19.
BY KIND OF MONTH: falling, flat (within 5 % either way), rising, by direction 25's list (../falling/pool/tables/months.csv): view B's link in each. By size too: 6 large coins (BTC ETH XRP DOGE LTC ADA), the others.
THE MARKET ITSELF (view M): the coins' average signal against the coins' average next move, the market's own last moves taken out: one series, so far fewer independent cases; shown with its error, it counts by the same mark.
ALSO: does it only follow the price? the link of the signals with the coin's last 24 hours. Holes counted.
EXPECTED: within 1 %, 1 hour ahead, a small link of the same sign (0.01 to 0.03), 1 to 4 bps, under the cost; at 24 h and more nothing beyond error; the signals mostly echo the last moves (after a fall, more buyers' money under the price)."""
import json, sys; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; D = Path("/root/depth"); COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); LARGE = "BTC ETH XRP DOGE LTC ADA".split(); HZ = (1, 4, 24, 120); LASTH = pd.Timestamp("2024-12-31 23:00")
def load():
    P = {c: pd.read_pickle(D / f"price_{c}.pkl") for c in COINS}; idx = pd.date_range("2022-11-01", LASTH, freq="h"); at, after = (pd.DataFrame({c: P[c][k] for c in COINS}).reindex(idx) for k in ("at", "after")); I = {}
    for k in (1, 5):
        o = {}
        for c in COINS: b = pd.read_pickle(D / f"book_{c}.pkl"); m = b["mean"]; o[c] = ((m[-k] - m[k]) / (m[-k] + m[k])).where(b["n"].squeeze() >= 30)
        I[k] = pd.DataFrame(o).reindex(idx)
    assert at.index[-1] <= LASTH; return at, after, I
def signals(I): return {f"{n} {k} %": x for k, i in I.items() for n, x in (("level", i - i.rolling(720, min_periods=360).mean()), ("change", i - i.shift(24)))}
def swing(at): return np.log(at).diff().rolling(720, min_periods=360).std()
def ahead(after, vol, h): return np.log(after.shift(-h) / after) / (vol * h ** .5)
def lasts(at, vol): return [np.log(at / at.shift(h)) / (vol * h ** .5) for h in HZ]
out_market = lambda x: x.sub(x.mean(axis=1), axis=0).where(x.notna().sum(axis=1) >= 8)
def left(s, L):
    """s less what the last moves (list of frames) explain, one regression for all"""
    y = s.to_numpy(); X = np.stack([l.to_numpy() for l in L], -1); ok = np.isfinite(y) & np.isfinite(X).all(-1); b = np.linalg.lstsq(X[ok], y[ok], rcond=None)[0]; r = np.where(ok, y - np.nan_to_num(X) @ b, np.nan); return pd.DataFrame(r, s.index, s.columns)
def link(s, f, h, n=500, seed=0):
    a, b = s.to_numpy(), f.to_numpy(); ok = np.isfinite(a) & np.isfinite(b)
    if ok.sum() < 1000: return None
    a, b = np.where(ok, a - a[ok].mean(), 0), np.where(ok, b - b[ok].mean(), 0); g = ((s.index - s.index[0]).total_seconds() // (86400 * max(2, 2 * h / 24))).astype(int); M = pd.DataFrame({"ab": (a * b).sum(1), "aa": (a * a).sum(1), "bb": (b * b).sum(1)}).groupby(np.asarray(g)).sum(); M = M[M.aa > 0].to_numpy()
    q = lambda m: m[..., 0] / np.sqrt(m[..., 1] * m[..., 2]); r = np.random.default_rng(seed); e = q(M[r.integers(0, len(M), (n, len(M)))].sum(1)).std(); c = q(M.sum(0)); return [round(float(c), 4), round(float(e), 4), round(float(c / e), 1)]
def fifths(s, raw):
    """half the gap between the next moves of the top and the bottom fifth of the coins, bps, average over hours"""
    s = s.where(raw.notna()); n = s.notna().sum(axis=1); k = (n / 5).round().clip(lower=1); r = s.rank(axis=1); hi, lo = r.gt(n - k, axis=0), r.le(k, axis=0); g = ((raw.where(hi).mean(axis=1) - raw.where(lo).mean(axis=1)) / 2)[n >= 10]; return round(1e4 * float(g.mean()), 2)
def kinds():
    m = pd.read_csv(HERE.parent / "falling/pool/tables/months.csv", index_col=0); m.index = pd.to_datetime(m.index); return m[[c for c in m if "move" in c][0]]
def table(at, after, I, names=None):
    vol = swing(at); S = signals(I); L = [out_market(l) for l in lasts(at, vol)]; K = kinds(); mv = K.reindex(at.index.to_period("M").to_timestamp()).to_numpy(); kind = {"falling": mv < -.05, "flat": np.abs(mv) <= .05, "rising": mv > .05}; O = {}
    for n, s in S.items():
        A = (s / s.rolling(720, min_periods=360).std()).clip(-3, 3); m = out_market(A); B = left(m, L); O[n] = {"follows its last 24 hours": link(A, lasts(at, vol)[2], 24)}
        for h in HZ:
            f = ahead(after, vol, h); fm = out_market(f); raw = np.log(after.shift(-h) / after); o = {"A": link(A, f, h), "B": link(B, fm, h), "B 2023": link(B[:"2023"], fm[:"2023"], h), "B 2024": link(B["2024":], fm["2024":], h), "bps a side, fifths": fifths(B, raw), "bps, market out only": fifths(m, raw)}
            o |= {f"B {k}": link(B[w], fm[w], h) for k, w in kind.items()} | {"B large": link(B[LARGE], fm[LARGE], h), "B others": link(B.drop(columns=LARGE), fm.drop(columns=LARGE), h)}
            av = lambda x: x.mean(axis=1).where(x.notna().sum(axis=1) >= 8).to_frame("m"); M = left(av(A), [av(l) for l in lasts(at, vol)]); o |= {"M": link(M, av(f), h), "M 2023": link(M[:"2023"], av(f)[:"2023"], h), "M 2024": link(M["2024":], av(f)["2024":], h)}
            o["M COUNTS"] = bool(o["M"] and abs(o["M"][2]) >= 3 and o["M 2023"] and o["M 2024"] and o["M 2023"][0] * o["M 2024"][0] > 0); o["COUNTS"] = bool(o["B"] and abs(o["B"][2]) >= 3 and o["B 2023"] and o["B 2024"] and o["B 2023"][0] * o["B 2024"][0] > 0); O[n][f"{h} h"] = o
    return O, K
def read():
    at, after, I = load(); O, K = table(at, after, I); K = K["2023":"2024"]; O["months"] = {"falling": int((K < -.05).sum()), "flat": int((K.abs() <= .05).sum()), "rising": int((K > .05).sum())}; n = I[1]["2023":]; O["coin-hours with a signal, of those priced"] = round(float(n.notna().sum().sum() / at["2023":].notna().sum().sum()), 3)
    (HERE / "measure.json").write_text(json.dumps(O, indent=0) + "\n"); f = lambda v: f"{v[0]:+.3f} ({v[2]:+.1f})" if v else ""; md = ["| signal | ahead | A bare | B what is left | 2023 | 2024 | falling | flat | rising | large | others | market | market 2023 | market 2024 | bps a side | bps, market out only | counts |", "|" + "---|" * 17]
    for s, o in O.items():
        if s[:5] in ("level", "chang"): md += [f"| {s} | {h} | " + " | ".join(f(v[k]) for k in ("A", "B", "B 2023", "B 2024", "B falling", "B flat", "B rising", "B large", "B others", "M", "M 2023", "M 2024")) + f" | {v['bps a side, fifths']} | {v['bps, market out only']} | {'YES' if v['COUNTS'] else ''}{' MARKET' if v['M COUNTS'] else ''} |" for h, v in o.items() if h[-1] == "h"]
    (HERE / "measure.md").write_text("Link (errors from 0). " + json.dumps(O["months"]) + "\n\n" + "\n".join(md) + "\n"); print("\n".join(md)); print(O["months"], O["coin-hours with a signal, of those priced"], {s: o["follows its last 24 hours"] for s, o in O.items() if isinstance(o, dict) and "1 h" in o})
def test():
    """made-up prices and books: no link gives none; a book that knows the next hour is found; a book that copies the last hour is not, once the last moves are out; hours after a date change nothing before it"""
    r = np.random.default_rng(3); idx = pd.date_range("2022-11-01", LASTH, freq="h"); e = pd.DataFrame(r.normal(0, .01, (len(idx), 25)), idx, COINS); lp = e.cumsum(); at, after = np.exp(lp), np.exp(lp); noise = lambda: pd.DataFrame(r.normal(0, .1, e.shape), idx, COINS); nxt = e.shift(-1).fillna(0)
    for name, b in (("nothing", noise()), ("knows the next hour", noise() + nxt), ("copies the last hour", noise() + 5 * e)):
        O, _ = table(at, after, {1: b.clip(-1, 1), 5: noise()}); v = O["level 1 %"]; print(name, "| 1 h:", v["1 h"]["A"], v["1 h"]["B"], v["1 h"]["bps a side, fifths"], "| 24 h:", v["24 h"]["B"], "| last 24 h:", v["follows its last 24 hours"], "| cells that count:", sum(x["COUNTS"] + x["M COUNTS"] for q in O.values() for h, x in q.items() if h[-1] == "h" and isinstance(x, dict)))
    b = noise(); c = b.copy(); c["2024-06-01":] = 0; x, y = signals({1: b})["level 1 %"][:"2024-05-31"], signals({1: c})["level 1 %"][:"2024-05-31"]; assert x.equals(y); print("later hours changed, the signals before are the same: ok")
if __name__ == "__main__": {"test": test, "read": read}[sys.argv[1]]()
