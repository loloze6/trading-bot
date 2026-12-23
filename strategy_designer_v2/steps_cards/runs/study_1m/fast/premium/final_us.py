"""The single reading of the premium direction's one candidate, `us_buyers`, on 2022-01-01 to 2026-08-31.
  VENV_PYTHON final_us.py check     the same code on days to 2021: must give wave2's t 3.69 (and re-fetches Oct to Dec 2021 to test the fetch). Reads nothing later.
  VENV_PYTHON final_us.py read      ONCE, only after the study session's written yes. fast.panel writes final_reads/us_buyers.json and refuses a second time.
THE RULE (wave2.py's `avg24 long`, nothing changed): five gaps, Coinbase BTC against Kraken spot, Bitfinex, Binance spot (USDT), Deribit's index, and Coinbase ETH against
Kraken spot; each averaged over 4 hours, as z of its last 30 days (720 hours, 480 at least); their average, as z again; over 2 = buy every coin at the next hour, kept until
24 hours after the last such hour, unless an hour under -2 comes first; never short. Equal money a coin, no borrowing.
SAID BEFORE THE READING (2026-12-24): Kraken's reference is its SPOT close all along (the traded prices become Futures' in 2022-03: a gap to a perpetual is another thing).
TWO PRICES IN ONE RUN (BRIEFS rule 16; the checker rebuilds the rule first): Binance's spot closes from 2022-01-01, and Kraken Futures' MARK price, the bot's market, from 2022-04-01
(it opened on 2022-03-22/23). Kraken's traded prices (fast.panel) are shown beside. Coins: the 25, each when fast.panel has it (90 days after its first bar).
IT HOLDS IF, on BOTH: Sharpe after costs and funding at least 0.5, and it still earns one hour late. One of the two failing = it fails.
Every price is fetched and counted BEFORE the reading is written down: a short source stops the run with nothing judged and nothing spent. Shown beside, not judged: t beyond holding, each year, beside the bot.
What I expect: it is as likely to fail as to pass. For: slow, five measures agree, 2 random shifts in 1,000 do as well. Against: buying only was chosen after a look, half of
the gain is 2017 and 2021, 2018 lost and 2019 gave 0.16, the gap shrinks each year (us_buyers_premium.md), and the years from 2022 hold a long fall.
Why this can't leak: every gap uses closed hours; fast.py earns from the next hour; Coinbase's candle is 5 minutes late, covered by the one-hour-late line."""
import json, sys, numpy as np, pandas as pd, fetch as f, wave1 as w
fast = w.fast; NAME = "us_buyers"; MODE = sys.argv[1]; T = f.T
def more(a, z):
    """The five series' closes on [a, z), 1h, by the fetch.py routes."""
    out, step = {}, 300 * 3600
    for c in ("BTC", "ETH"):
        g = lambda t: json.loads(f.get(f"https://api.exchange.coinbase.com/products/{c}-USD/candles?granularity=3600&start={pd.Timestamp(t, unit='s').strftime('%Y-%m-%dT%H:%M:%SZ')}&end={pd.Timestamp(min(t + step - 3600, T(z) - 3600), unit='s').strftime('%Y-%m-%dT%H:%M:%SZ')}"))
        d = pd.DataFrame([r for x in f.many(g, range(T(a), T(z), step), 4) for r in x]).drop_duplicates(0); out[f"coinbase {c}"] = d.set_index(pd.to_datetime(d[0], unit="s"))[4].sort_index()
    def month(m):
        k = f.zipfile.ZipFile(f.io.BytesIO(f.get(f"https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1h/BTCUSDT-1h-{m:%Y-%m}.zip"))); d = pd.read_csv(k.open(k.namelist()[0]), header=None, low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype({0: "int64", 4: float})
        return pd.Series(d[4].to_numpy(), pd.to_datetime(d[0].where(d[0] < 1e14, d[0] // 1000), unit="ms"))
    out["binance BTC"] = pd.concat(f.many(month, pd.date_range(a, z, freq="MS", inclusive="left"), 8))
    t, x = T(a) * 1000, []
    while t < T(z) * 1000:
        y = json.loads(f.get(f"https://api-pub.bitfinex.com/v2/candles/trade:1h:tBTCUSD/hist?limit=5000&sort=1&start={t}&end={T(z) * 1000 - 1}")); x += y; f.time.sleep(2.5)
        if len(y) < 2: break
        t = y[-1][0] + 1
    d = pd.DataFrame(x).drop_duplicates(0); out["bitfinex BTC"] = d.set_index(pd.to_datetime(d[0], unit="ms"))[2]
    g = lambda t: json.loads(f.get(f"https://www.deribit.com/api/v2/public/get_funding_rate_history?instrument_name=BTC-PERPETUAL&start_timestamp={t}000&end_timestamp={min(t + 700 * 3600, T(z)) }000"))["result"]
    d = pd.DataFrame([r for x in f.many(g, range(T(a), T(z), 700 * 3600), 3) for r in x]).drop_duplicates("timestamp"); s = pd.Series(d.index_price.to_numpy(float), pd.to_datetime(d.timestamp, unit="ms") - pd.Timedelta("1h")).sort_index(); out["deribit BTC"] = s[pd.Timestamp(a):]
    return pd.DataFrame({k: v[~v.index.duplicated()] for k, v in out.items()})[pd.Timestamp(a):pd.Timestamp(z) - pd.Timedelta("1h")].asfreq("1h")
def old(): cb, b, bf, d = w.load("coinbase")["close"], w.load("binance"), w.load("bitfinex")["close"], w.load("deribit"); return pd.DataFrame({"coinbase BTC": cb.BTC, "coinbase ETH": cb.ETH, "binance BTC": b["spot", "close"].BTC, "bitfinex BTC": bf.BTC, "deribit BTC": d["index"].BTC})
def spot(c, z): d = pd.read_csv(fast.cs.LOCAL / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "close"]); s = pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp)); return s[~s.index.duplicated()][:pd.Timestamp(z) - pd.Timedelta("1h")]
def rule(X, px, z):
    C = px["close"]; ix = C.index; X = X.reindex(ix); K = {c: spot(c, z).reindex(ix).ffill() for c in ("BTC", "ETH")}; gap = lambda a, k: w.z((a / k - 1).rolling(4).mean())
    a = w.z(pd.concat([gap(X["coinbase BTC"], K["BTC"]), gap(X["coinbase BTC"], X["bitfinex BTC"]), gap(X["coinbase BTC"], X["binance BTC"]), gap(X["coinbase BTC"], X["deribit BTC"]), gap(X["coinbase ETH"], K["ETH"])], axis=1).mean(axis=1))
    return pd.DataFrame(np.repeat(w.extreme(a, 24).clip(lower=0).to_numpy()[:, None], C.shape[1], 1), ix, C.columns)
def beyond(pos, px, k=0):
    h, r, g, c, f_, t, n = fast.run(pos, px, k); d = ((g - c - f_).sum(axis=1) / n).fillna(0).resample("D").sum(); m = (r.sum(axis=1) / n).fillna(0).resample("D").sum(); on = (d != 0).idxmax(); x = (d - (h.sum(axis=1) / n).fillna(0)[on:].mean() * m)[on:]; return d[on:], round(float(x.mean() / x.std() * len(x) ** .5), 2)
def binance(a, z):
    """Spot closes, 1h, the 25 coins against USDT, months of [a, z)."""
    def one(j):
        c, m = j; b = f.get(f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/1h/{c}USDT-1h-{m:%Y-%m}.zip", b"")
        if not b: return c, None
        k = f.zipfile.ZipFile(f.io.BytesIO(b)); d = pd.read_csv(k.open(k.namelist()[0]), header=None, low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype({0: "int64", 4: float}); return c, pd.Series(d[4].to_numpy(), pd.to_datetime(d[0].where(d[0] < 1e14, d[0] // 1000), unit="ms"))
    r = {}
    for c, x in f.many(one, [(c, m) for c in fast.COINS for m in pd.date_range(a, z, freq="MS", inclusive="left")], 32):
        if x is not None: r.setdefault(c, []).append(x)
    return pd.DataFrame({c: (lambda s: s[~s.index.duplicated()])(pd.concat(v).sort_index()) for c, v in r.items()}).asfreq("1h")[pd.Timestamp(a):pd.Timestamp(z) - pd.Timedelta("1h")]
def mark(a, z):
    """Kraken Futures' mark price, 1h closes, in pages of 1,000 hours."""
    def one(j):
        c, t = j; y = json.loads(f.get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{'XBT' if c == 'BTC' else c}USD/1h?from={t}&to={min(t + 1000 * 3600, T(z)) - 3600}", b'{"candles": []}')); return c, [(q["time"], float(q["close"])) for q in y["candles"]]
    r = {}
    for c, x in f.many(one, [(c, t) for c in fast.COINS for t in range(T(a), T(z), 1000 * 3600)], 6): r.setdefault(c, []).extend(x)
    return pd.DataFrame({c: pd.Series(dict(v)) for c, v in r.items() if v}).pipe(lambda d: d.set_axis(pd.to_datetime(d.index.astype("int64"), unit="ms"))).sort_index().asfreq("1h")[pd.Timestamp(a):pd.Timestamp(z) - pd.Timedelta("1h")]
def holes(D, a): n = D[a:]; return {c: int(n[c][n[c].first_valid_index():n[c].last_valid_index()].isna().sum()) for c in n if n[c].notna().any()}
if MODE == "check":
    px = fast.panel("1h"); X = old(); o = fast.judge(rule(X, px, "2022-01-01"), px, NAME, save=False, verbose=False); L = o["1 bar late"]; o = o["as decided"]; print("to 2021: t", o["t"], "(wave2: 3.69)", o["sharpe by year"], "beyond holding", beyond(rule(X, px, "2022-01-01"), px)[1], "(2.12) | one hour late: t", L["t"], "sharpe", L["sharpe"]); assert abs(o["t"] - 3.69) < .05
    N = more("2021-10-01", "2022-01-01"); q = X.reindex(N.index); print("Oct to Dec 2021 fetched again: hours that differ", {c: int(((N[c] / q[c] - 1).abs() > 1e-9).sum()) for c in N}, "missing", N.isna().sum().to_dict(), "of", len(N))
    B = binance("2021-11-01", "2022-01-01"); q = w.load("binance")["spot", "close"].reindex(B.index); print("Binance's prices fetched again:", B.shape, "hours that differ", int(((B / q.reindex(columns=B.columns) - 1).abs() > 1e-9).sum().sum()))
if MODE == "read":
    N = more("2022-01-01", "2026-09-01"); X = pd.concat([old(), N]); miss = N.isna().sum().to_dict(); print("signal: missing hours", miss, "of", len(N)); B, K = binance("2021-11-01", "2026-09-01"), mark("2022-03-22", "2026-09-01")
    hb, hk = holes(B, "2022"), holes(K, "2022-04"); print("Binance", B.shape, "holes", hb, "\nmark", K.shape, "holes", hk)
    assert max(miss.values()) < .02 * len(N) and len(N) == 40896 and min(B.shape[1], K.shape[1]) >= 23 and max(hb.values()) < 400 and max(hk.values()) < 400 and B.index[-1] == K.index[-1] == pd.Timestamp("2026-08-31 23:00"), "a source is short: stop, nothing judged, nothing spent"
    px = fast.panel("1h", final=NAME); pos = rule(X, px, "2026-09-01"); seen = px["close"].notna(); ok = []; pd.to_pickle({"signal": X, "binance": B, "mark": K}, "/root/premium_cache/final_us.pkl")
    for n, D, a in (("binance", B, "2022-01-01"), ("kraken_mark", K, "2022-04-01"), ("kraken_traded", px["close"], "2022-01-01")):
        C = D.reindex(index=px["close"].index, columns=px["close"].columns); C = C.where(seen.cummax()).dropna(axis=1, how="all"); q = {"close": C, "bar": "1h", "from": a, "read": "2022 on, once"}; o = fast.judge(pos[C.columns], q, f"{NAME}_{n}"); d, b = beyond(pos[C.columns], q); print(n, "| t beyond holding", b); d.rename("ret").to_csv(w.HERE / f"{NAME}_{n}_daily.csv", float_format="%.6g")
        z, l = o["as decided"], o["1 bar late"]; v = bool(z["sharpe"] >= .5 and l["sharpe"] > 0 and l["after costs"] > 0); print(n, "HOLDS" if v else "FAILS", z["sharpe"], l["sharpe"]); ok += [v] if n != "kraken_traded" else []
    print("BOTH: HOLDS" if all(ok) else "FAILS")
