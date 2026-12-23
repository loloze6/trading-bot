"""Fifth rule of RUN.md: bets A, B, C on Binance perpetuals, 2022-01-01 to 2024-12-31.   /root/venv/bin/python -W ignore events/late.py fetch|run|kraken
Every date asked of an archive passes day_ok(): nothing from 2025-01-01 on. Bets whose exit would fall in 2025 are left out and counted.
Why this can't leak: an event counts from its publication or first trade; the perpetual had traded an hour before; prices are averages of the first whole minute after each time; a perpetual that
closes during the bet is kept, at its last hour's average."""
import functools, io, json, os, re, sys, time, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import prices as P, study as S, classify as K
from fetch_binance_daily import ls, get
M, H, DAY = S.M, S.H, S.DAY; A0, END = 1640995200000, 1735689600000; L = P.D / "late"; L.mkdir(exist_ok=True); COST, WIDE = 20e-4, 40e-4
def day_ok(d): assert A0 - 40 * DAY <= d < END, f"{pd.Timestamp(d, unit='ms')} is not to be read"; return pd.Timestamp(d, unit="ms").strftime("%Y-%m-%d")
def table(b, cols): z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=cols, low_memory=False); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).values
def spot_open(c):
    """First bar of a coin on Binance spot (dollar or BTC pair), ms; None if none by the end of 2024."""
    f = L / f"open-{c}.json"
    if not f.exists():
        x = []
        for p in (c + "USDT", c + "BTC", c + "FDUSD", c + "BUSD"):
            k = [k for k in ls(f"data/spot/monthly/klines/{p}/1h/") if k.endswith(".zip") and k[-11:-4] <= "2024-12"]
            if k: h = table(get(f"https://data.binance.vision/{k[0]}"), [0])[0, 0]; x.append((h, p))
        t = None
        if x:
            h, p = min(x); t = h
            if h >= A0 - 40 * DAY: m = P._z(f"https://data.binance.vision/data/spot/daily/klines/{p}/1m/{p}-1m-{day_ok(h // DAY * DAY)}.zip"); t = table(m, [0])[0, 0] if m else h
        P.save(f, lambda q: q.write_text(json.dumps(t)))
    return json.loads(f.read_text())
NAMES = lambda c: [q + c + "USDT" for q in ("", "1000", "1000000", "1M")]
@functools.lru_cache(None)
def perps():
    f = L / "perps.json"
    if not f.exists(): P.save(f, lambda q: q.write_text(json.dumps([p.split("/")[-2] for p in ls("data/futures/um/daily/klines/", "/")])))
    return set(json.loads(f.read_text()))
def minutes(sym, d):
    """[ms, average price, high, close, volume] of a perpetual's minutes for one day; empty if the archive has none."""
    f = L / f"{sym}-{int(d)}.npy"
    if not f.exists():
        b = P._z(f"https://data.binance.vision/data/futures/um/daily/klines/{sym}/1m/{sym}-1m-{day_ok(d)}.zip"); a = table(b, [0, 2, 4, 5, 7]) if b else np.zeros((0, 5))
        if len(a): a = np.c_[a[:, 0], np.where(a[:, 3] > 0, a[:, 4] / np.maximum(a[:, 3], 1e-12), a[:, 2]), a[:, 1], a[:, 2], a[:, 3]]
        P.save(f, np.save, a)
    return np.load(f)
def rates(sym):
    f = L / f"rates-{sym}.npy"
    if not f.exists(): ks = [k for k in ls(f"data/futures/um/monthly/fundingRate/{sym}/") if k.endswith(".zip") and "2021-12" <= k[-11:-4] <= "2024-12"]; x = [table(get(f"https://data.binance.vision/{k}"), [0, 2]) for k in ks]; P.save(f, np.save, np.concatenate(x) if x else np.zeros((0, 2)))
    return np.load(f)
def path(sym, a, z): x = [minutes(sym, d) for d in range(int(a // DAY * DAY), int(z) + 1, DAY)]; x = np.concatenate(x); return x[(x[:, 0] >= a) & (x[:, 0] <= z)]
def bet(c, a, hold):
    """Short of coin c from the first whole minute at or after a, for hold ms. None if no perpetual had traded for an hour."""
    z = a + hold
    for s in NAMES(c):
        if s not in perps(): continue
        x = path(s, a - 2 * H, min(z + 10 * M, END - 1)); t = x[x[:, 4] > 0]
        if not len(t) or t[0, 0] > a - H or not (t[:, 0] >= a).any() or t[t[:, 0] >= a][0, 0] > a + 15 * M: continue
        i = t[t[:, 0] >= a][0]; last = t[-1, 0]; closed = last < z - H; q = t[t[:, 0] >= z]; out = t[t[:, 0] > last - H, 3].mean() if closed or not len(q) else q[0, 1]; stop = last if closed else z
        r = rates(s); paid = float(r[(r[:, 0] > i[0]) & (r[:, 0] <= stop), 1].sum()); n = int(((r[:, 0] > i[0]) & (r[:, 0] <= stop)).sum()); b = path("BTCUSDT", a, stop); w = t[(t[:, 0] >= i[0]) & (t[:, 0] <= stop)]
        return {"perp": s, "move": 1 - out / i[1], "funding": paid, "payments": n, "rise": w[:, 2].max() / i[1] - 1, "closed": bool(closed), "btc": b[-1, 1] / b[0, 1] - 1, "a": i[0]}
    return None
def events():
    E = [e for e in K.main() if A0 <= e[2] < END]; X = []; seen = set()
    with ThreadPoolExecutor(12) as ex: op = dict(zip(q := sorted({e[1] for e in E if e[0] in ("list", "delist")}), ex.map(spot_open, q)))
    for k, c, t, *_ in E:
        o = op.get(c)
        if k == "delist" and o and t > o + DAY: X.append(("A delist", c, t, M, 24))
        if k == "list" and o and c not in seen and t - 2 * H < o < t + 30 * DAY: seen.add(c); X.append(("B open on Binance", c, int(o), 61 * M, 72, t))
    d = pd.read_csv(HERE / "share/openings_upbit_late.csv"); d["t"] = pd.to_datetime(d.first_minute_utc).astype("datetime64[ms]").astype("int64"); d = d[(d.t >= A0) & (d.t < END) & ~d.coin.isin(P.NEVER)]
    with ThreadPoolExecutor(12) as ex: up = dict(zip(d.coin, ex.map(spot_open, d.coin)))
    return X + removals() + [("C open on Upbit", r.coin, int(r.t), 61 * M, 24) for r in d.itertuples() if up[r.coin] and r.t > up[r.coin] + 7 * DAY]
def removals():
    """Bets D and E: warning tags put on coins, and delistings of dollar perpetuals; coins from the title (from the text for the notice of 2023-07-26 that created the tag)."""
    X = []; R = sorted({r["code"]: r for r in map(json.loads, open(P.D / "notices.jsonl"))}.values(), key=lambda r: r["ms"]); known = {s[:-4] for s in perps() if s.endswith("USDT")}; base = lambda w: next((b for b in (w, "1000" + w, "1000000" + w, "1M" + w) if b in known), None)
    for r in R:
        t = r["title"]
        if not A0 <= r["ms"] < END: continue
        if re.search("Monitoring Tag to Include", t): k, z = "D warning tag", re.split(" on 20| and Remove", t.split("to Include")[1])[0]
        elif t.startswith("Introducing Seed Tags & Monitoring Tags"): k, z = "D warning tag", " ".join(re.findall(r"\(([A-Z0-9]+)\)", r["text"].split("compared to other listed tokens")[2].split("Binance will conduct")[0]))
        elif re.search("Futures", t) and re.search("Will Delist", t) and not re.search("COIN-M |Coin-Margined|Quarterly", t): k, z = "E perpetual removed", re.sub(r"USDⓈ-M|USDT-Margined|Futures|FTT Margin Pairs", lambda m: "FTT" if "FTT" in m[0] else " ", t.split("Delist", 1)[1])
        else: continue
        for w in dict.fromkeys(re.findall(r"[A-Z0-9]{2,}", z)):
            c = re.sub("(?<=..)USDT$", "", w); c = re.sub("^1000(?=[A-Z])", "", c)
            if base(c) and c not in P.NEVER: X.append((k, c, r["ms"], M, 24))
    return X
def elsewhere(c, o, t):
    """Bet B asks for a coin already traded: a Gate.io price a day before the notice, the same coin (within 30 % of Binance's perpetual, or unknown when there is none, an hour after opening)."""
    m = lambda x: pd.Timestamp(x, unit="ms").strftime("%Y%m"); g = []
    for x in (t - DAY, o + H):
        f = L / f"GATE-{c}-{m(x)}.npy"
        if not f.exists():
            assert x < END; b = P._z(f"https://download.gatedata.org/spot/candlesticks_1m/{m(x)}/{c}_USDT-{m(x)}.csv.gz"); a = np.zeros((0, 2))
            if b: import gzip; q = pd.read_csv(io.BytesIO(gzip.decompress(b)), header=None)[[0, 2]].astype(float).values; q[:, 0] *= 1000; a = q[np.argsort(q[:, 0])]
            P.save(f, np.save, a)
        a = np.load(f); i = np.searchsorted(a[:, 0], x); g.append(a[i, 1] if i < len(a) and a[i, 0] - x < 15 * M else None)
    return g
def one(e):
    k, c, t, lag, h = e[:5]; R = []
    if t + lag + H + h * H + 10 * M >= END: return [{"kind": k, "coin": c, "t": t, "cut": True}]
    if k[0] == "B":
        g = elsewhere(c, t, e[5]); same = None
        if g[0] and g[1]:
            for s in NAMES(c):
                if s in perps():
                    x = path(s, t + H, t + H + 15 * M)
                    if len(x): same = abs(x[0, 1] / (g[1] * (float(s[: -len(c) - 4].replace("1M", "1000000") or 1))) - 1) < .3; break
        k = k if g[0] and same is not False else "B2 no price elsewhere"
    for n, d in (("main", 0), ("5 min", 4 * M), ("15 min", 14 * M), ("an hour late", H)): x = bet(c, t + lag + d, h * H); R.append({"kind": k, "coin": c, "t": t, "entry": n, **(x or {})})
    return R
def tell(q):
    g = q["move"] + q.funding; n = g - 2 * COST; day = q.t // DAY; y = pd.to_datetime(q.t, unit="ms").dt.year; T = lambda v: S.tstat(v, day); i = n.idxmin()
    return {"cases": len(q), "days": int(day.nunique()), "price move, bps": round(1e4 * q["move"].mean()), "funding, bps": round(1e4 * q.funding.mean()), "after 20 a side, bps": round(1e4 * n.mean()), "middle case": round(1e4 * n.median()), "after 40 a side": round(1e4 * (g.mean() - 2 * WIDE)), "t by day": T(n), "t by day, 40 a side": T(g - 2 * WIDE), "less BTC, t": T(n + q.btc),
            "won, of 100": round(100 * (n > 0).mean()), "average win / average loss": round(float(n[n > 0].mean() / -n[n <= 0].mean()), 2) if (n > 0).any() and (n <= 0).any() else None, "worst case": [q.coin[i], round(100 * n[i], 1)], "its loss with a tenth of the account, %": round(10 * n[i], 1), "worst rise during a bet, %": round(100 * q.rise.max()), "closed during the bet": int(q.closed.sum()), "by year, bps [cases]": {int(a): [round(1e4 * v.mean()), len(v)] for a, v in n.groupby(y)}}
if __name__ == "__main__":
    perps()
    if sys.argv[1] == "fetch":
        E = events(); print(pd.Series([e[0] for e in E]).value_counts().to_dict(), flush=True); t0 = time.time()
        with ThreadPoolExecutor(16) as ex: R = list(ex.map(one, E))
        print("cases with a perpetual", sum(len(r) > 1 and "perp" in r[0] for r in R), f"{time.time() - t0:.0f} s")      # counts only: the result is read by `run`
    if sys.argv[1] == "run":
        E = events(); R = pd.DataFrame([x for e in E for x in one(e)]); R.to_csv(S.OUT / "trades_late.csv.gz", index=False, float_format="%.6g"); out = {"cut at the end of 2024": int(R["cut"].notna().sum()) if "cut" in R else 0}; R = R[R.entry.notna()]
        F = R[R.kind.str[0].isin(list("ADE"))].sort_values("t"); F = F[~(F.groupby(["coin", "entry"]).t.diff() < 3 * DAY)].assign(kind="F any removal (A, D, E)"); R = pd.concat([R, F], ignore_index=True)     # the same coin named again within 3 days counts once
        for k, x in R.groupby("kind"):
            out[k] = {"events": int(x[["coin", "t"]].drop_duplicates().shape[0])}
            for n, q in x[x.perp.notna()].groupby("entry", sort=False): q = q.reset_index(drop=True); q["closed"] = q.closed.astype(bool); out[k][n] = tell(q)
            m = out[k].get("main"); l = out[k].get("an hour late")
            if m: out[k]["bar"] = "not judged: under 20 cases or 10 days" if m["cases"] < 20 or m["days"] < 10 else "PASSES" if (m["t by day"] or 0) >= 2.5 and l["after 20 a side, bps"] > 0 and sum(v[0] > 0 for v in m["by year, bps [cases]"].values()) >= 2 else "fails"
            print("\n##", k, "| events", out[k]["events"], "|", out[k].get("bar")); [print("  ", n, json.dumps(v)) for n, v in out[k].items() if isinstance(v, dict)]
        (S.OUT / "late.json").write_text(json.dumps(out, indent=1) + "\n"); print(out["cut at the end of 2024"], "cut")
    if sys.argv[1] == "kraken":     # was the coin on Kraken Futures at the time? Counts its mark-price candles from 2 h before to 2 h after the entry; the prices are not kept. A contract Kraken removed since may answer nothing: "no" can be "no longer known".
        R = pd.read_csv(S.OUT / "trades_late.csv.gz"); R = R[(R.entry == "main") & R.perp.notna()].reset_index(drop=True); LIST = {x["symbol"] for x in json.load(urllib.request.urlopen(urllib.request.Request("https://futures.kraken.com/derivatives/api/v3/instruments", headers={"User-Agent": "research-client"}), timeout=60))["instruments"]}
        def there(c, a):
            s = f"PF_{'XBT' if c == 'BTC' else c}USD"; u = f"https://futures.kraken.com/api/charts/v1/mark/{s}/1h?from={int(a // 1000 - 7200)}&to={int(a // 1000 + 7200)}"; assert a + 2 * H < END
            for i in range(5):
                try: return len(json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60)).get("candles") or []), s in LIST
                except urllib.error.HTTPError as e:
                    if e.code in (400, 404): return 0, s in LIST
                    time.sleep(2 ** i)
                except Exception: time.sleep(2 ** i)
            raise RuntimeError(s)
        with ThreadPoolExecutor(4) as ex: X = list(ex.map(lambda r: there(r.coin, r.a), R.itertuples()))
        R["kraken"] = [x[0] > 0 for x in X]; R["listed today"] = [x[1] for x in X]; R["year"] = pd.to_datetime(R.t, unit="ms").dt.year; print("control, BTC on 2023-06-01:", there("BTC", 1685577600000))
        out = {k: {"cases": len(x), "on Kraken Futures at the time": int(x.kraken.sum()), "coins": sorted(x.coin[x.kraken]), "of those, by year": x[x.kraken].year.value_counts().sort_index().to_dict(), "listed there on 2026-12-24": int(x["listed today"].sum())} for k, x in R.groupby("kind")}
        for k, x in R[R.kraken].groupby("kind"): out[k]["those cases alone, on Binance's prices"] = tell(x.assign(closed=x.closed.astype(bool)).reset_index(drop=True))
        (S.OUT / "late_kraken.json").write_text(json.dumps(out, indent=1, default=int) + "\n"); print(json.dumps(out, indent=1, default=int))
