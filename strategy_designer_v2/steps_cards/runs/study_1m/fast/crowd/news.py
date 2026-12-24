"""The news trial: does what the press writes about crypto, how much and in what tone, precede anything that prices do not already show? Days to 2021.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/news.py fetch [DAYS_AT_MOST] | measure
Written before any result (2026-12-24). Source: GDELT 2's knowledge files (data.gdeltproject.org, free, no key; the English-language press, one file every 15 minutes with each article's address, title, tone).
Days: 8 whole months, every 6th from 2018-01 to 2021-07 (January and July), about 23,500 files, read and thrown away; only counts are kept, per file and coin.
An article is about crypto when its address or title holds bitcoin, crypto, ethereum, blockchain, altcoin, or a coin's own name (NAMES; names that are plain words are left out). Tone: GDELT's own (under 0: negative).
SIX MEASURES (they count as tries: 34 to 39), at each hour's close, on what was published before it; each with its way written now:
  attention, market   log(share of all articles that are on crypto over 24 h / the same over the 7 days before)     -> the average coin RISES over the next 4 h, 24 h (attention is bought: what we saw of trades)
  tone, market        average tone of the crypto articles over 24 h minus the 7 days before                          -> the average coin goes AGAINST it (fear overshoots): 4 h, 24 h
  attention, coin     log((1 + coin's articles over 24 h) / (1 + its daily average over the 7 days before)), less the average coin's -> the coin beats the average coin: 4 h, 24 h (coins with 1 article a day at least)
Each is a straight line on the next return WITH what prices already show beside it: the last 4 h, 24 h and 7 days' returns, the last 24 h's swing against its 30 days', the last 24 h's dollars against theirs.
Its t: errors taken by whole days (all hours and coins of a day together, and the day after). Shown too: the t without the price terms, and the size of the effect: bps for a usual change of the signal.
WHAT THE TRIAL CAN SEE: about 185 days; a true link worth a Sharpe of 1.5 shows t of about 1 here, so it cannot prove anything: it decides only whether to read the rest.
GO ON (all of 2018 to 2021 downloaded, then a rule under the direction's bar, t 3.3) if at least one measure has t of 1.5 or more in the way written. By luck alone this happens about 1 time in 3. Otherwise
the answer is: no sign of it, on 8 months. Expected: attention follows prices, and nothing is left once they are beside it.
Why this can't leak: a file is listed before the time in its name (card news_coverage.md); an hour uses files named inside it (:00 to :45), so all are out at its close; windows look back only; no file after 2021-12."""
import io, json, os, re, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
CACHE = Path(os.environ["STUDY_CACHE"]) / "news"; MONTHS = ["2018-01", "2018-07", "2019-01", "2019-07", "2020-01", "2020-07", "2021-01", "2021-07"]
NAMES = {"BTC": "bitcoin", "ETH": "ethereum", "XRP": "xrp|ripple", "LTC": "litecoin", "BCH": "bitcoin.cash", "ADA": "cardano", "TRX": "tron.(?:trx|coin|crypto|price)|trx", "XMR": "monero", "ZEC": "zcash", "DOGE": "dogecoin", "DOT": "polkadot", "ALGO": "algorand", "FIL": "filecoin", "AAVE": "aave", "AVAX": "avax"}
ANY = re.compile("bitcoin|crypto(?!graph|spor)|ethereum|blockchain|altcoin|" + "|".join(NAMES.values()), re.I); EACH = {c: re.compile(p, re.I) for c, p in NAMES.items()}; TITLE = re.compile("<PAGE_TITLE>(.*?)</PAGE_TITLE>")
def get(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    raise err
def read(b):
    o = {"all": 0, "crypto": 0, "tone": 0.0, **{c: 0 for c in NAMES}}
    try: z = zipfile.ZipFile(io.BytesIO(b)); t = z.read(z.namelist()[0]).decode("utf8", "replace").split("\n")
    except (zipfile.BadZipFile, IndexError): return None
    for l in t:
        p = l.split("\t", 26)
        if len(p) < 16: continue
        o["all"] += 1; m = TITLE.search(p[26]) if len(p) > 26 else None; x = p[4] + " " + (m[1] if m else "")
        if ANY.search(x):
            o["crypto"] += 1; o["tone"] += float(p[15].split(",")[0] or 0)
            for c, r in EACH.items(): o[c] += bool(r.search(x))
    return o
def day(d):
    f = CACHE / f"{d}.csv"
    if f.exists(): return 0
    ts = pd.date_range(d, periods=96, freq="15min"); 
    with ThreadPoolExecutor(8) as ex: B = list(ex.map(lambda t: get(f"https://data.gdeltproject.org/gdeltv2/{t:%Y%m%d%H%M%S}.gkg.csv.zip"), ts))
    R = {t: read(b) for t, b in zip(ts, B) if b}; R = {t: r for t, r in R.items() if r}; x = pd.DataFrame.from_dict(R, orient="index"); x.index.name = "t"; x.to_csv(str(f) + ".part"); os.replace(str(f) + ".part", f); return len(x)
def fetch(most=None):
    CACHE.mkdir(parents=True, exist_ok=True); D = [str(d)[:10] for m in MONTHS for d in pd.date_range(m, periods=pd.Period(m).days_in_month)]; assert max(D) < "2022"; D = [d for d in D if not (CACHE / f"{d}.csv").exists()][:most]; t0 = time.time()
    with ProcessPoolExecutor(4) as ex:
        for i, n in enumerate(ex.map(day, D), 1):
            if i % 20 == 0 or i == len(D): print(i, "of", len(D), "days", round(time.time() - t0), "s", flush=True)
def ols(y, X, days):
    k = np.isfinite(y) & np.isfinite(X).all(axis=1); y, X, days = y[k], X[k], days[k]; X = np.column_stack([np.ones(len(y)), X]); A = np.linalg.pinv(X.T @ X); b = A @ X.T @ y; u = (y - X @ b)[:, None] * X; G = pd.DataFrame(u).groupby(days).sum(); full = G.reindex(range(int(days.min()), int(days.max()) + 1)).fillna(0).to_numpy()
    S = full.T @ full; S1 = full[1:].T @ full[:-1]; V = A @ (S + .5 * (S1 + S1.T)) @ A; return b[1], b[1] / V[1, 1] ** .5, len(y), len(np.unique(days))
def measure(name="news.json"):
    import crowd as K
    fast = K.fast; N = pd.concat([pd.read_csv(f, index_col=0, parse_dates=True) for f in sorted(CACHE.glob("*.csv"))]).sort_index(); assert N.index[-1] < pd.Timestamp("2022"); H = N.resample("h").sum(min_count=1); full = H["all"].notna(); X = K.extra(); C = X["close"].reindex(columns=fast.COINS).dropna(axis=1, how="all").asfreq("h").ffill(limit=6); V = X["value"].reindex(index=C.index, columns=C.columns); lr = np.log(C).diff(); m = lr.mean(axis=1)
    g = lambda s, n: s.rolling(n, min_periods=int(.9 * n)).sum(); wk = lambda s: g(s, 168).shift(24); H = H.reindex(pd.date_range(H.index[0], H.index[-1], freq="h"))
    att = np.log((g(H.crypto, 24) / g(H["all"], 24)) / (wk(H.crypto) / wk(H["all"]))); tone = g(H.tone, 24) / g(H.crypto, 24) - wk(H.tone) / wk(H.crypto); sg = {"attention, market": (att, 1), "tone, market": (tone, -1)}; out = {"files": int(len(N)), "days": int(len(N) / 96), "crypto articles a day, by month": {str(p): int(v) for p, v in (N.crypto.groupby(N.index.to_period("M")).sum() / N.crypto.groupby(N.index.to_period("M")).size() * 96).items()}, "share of all articles, of 1,000": round(1000 * N.crypto.sum() / N["all"].sum(), 1)}
    controls = lambda r, v: [g(r, 4), g(r, 24), g(r, 168), np.log(r.rolling(24).std() / r.rolling(720, min_periods=480).std()), np.log(v.rolling(24).mean() / v.rolling(720, min_periods=480).mean())]
    dn = lambda ix: (ix.normalize() - pd.Timestamp("2018-01-01")).days.to_numpy()
    def show(nm, h, y, s, P, days, way):
        k = np.isfinite(s); z = s / np.nanstd(s); b, t, n, d = ols(y, np.column_stack([z] + P), days); b0, t0, *_ = ols(y, z[:, None], days); o = out[f"{nm}, next {h} h"] = {"t in the way written": round(way * t, 2), "without the price terms": round(way * t0, 2), "bps for a usual change": round(1e4 * way * b, 1), "days": d, "rows": n}; print(f"{nm}, next {h} h", o)
    for nm, (s, way) in sg.items():
        P = [x.reindex(s.index).to_numpy() for x in controls(m, V.sum(axis=1))]
        for h in (4, 24): show(nm, h, m.rolling(h).sum().shift(-h).reindex(s.index).to_numpy(), s.to_numpy(), P, dn(s.index), way)
    cc = [c for c in NAMES if c in C]; a = pd.DataFrame({c: np.log((1 + g(H[c], 24)) / (1 + wk(H[c]) / 7)).where(wk(H[c]) >= 7) for c in cc}).where(C[cc].reindex(H.index).notna()); a = a.where(a.notna().sum(axis=1) >= 4); less = lambda x: x.sub(x.where(a.notna()).mean(axis=1), axis=0); st = lambda x: x.reindex(a.index)[cc].to_numpy().T.ravel(); P = [st(less(x[cc].reindex(a.index))) for x in controls(lr, V)]; days = np.tile(dn(a.index), len(cc))
    for h in (4, 24): show("attention, coin", h, st(less(lr[cc].rolling(h).sum().shift(-h).reindex(a.index))), st(less(a)), P, days, 1)
    q = [v["t in the way written"] for k, v in out.items() if isinstance(v, dict) and "t in the way written" in v]; out["GO ON"] = bool(max(q) >= 1.5); print({k: v for k, v in out.items() if "next" not in k}); (Path(__file__).resolve().parent / name).write_text(json.dumps(out, indent=1, default=float) + "\n")
if __name__ == "__main__": fetch(int(sys.argv[2]) if len(sys.argv) > 2 else None) if sys.argv[1] == "fetch" else measure()
