"""The ONE read of 2022 to 2026-08-31 for the direction's final candidate, panic_worst15 (minutes.py `worst`, unchanged): two venues in one run. NOT RUN before the study session answers yes.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/final.py dry                     the same code on 2021 only (already read): must equal minutes.py; and the waiting rule's test
  ... final.py count                     fetches both venues' closes after 2021 into STUDY_CACHE and prints COUNTS ONLY (bars, bars without a trade): no price, no return
  ... final.py read --study-said-yes     once; refuses a second time (final_reads/crowd_panic_worst15.json, as fast.panel's)
Why its own script: fast.panel has no 15-minute prices and fast.panel_from stops at 2021. The judge is fast.judge, unchanged.
Written before the read (2026-12-24; changed the same day on the study session's conditions, BRIEFS rule 16). The signal is computed on each venue's OWN prices, the 25 research coins as listed there:
  binance   Binance spot's 15-minute closes (where the rule was chosen), judged from 2022-01-01, warmed up on 2021
  kraken    Kraken Futures' 15-minute MARK price (made from quotes; where the bot would trade), from 2022-03; its first 20 days only warm up the usual swing
  kraken_trades   the same on its last trades, SHOWN, NOT JUDGED: they are stale (up to 55 % of a coin's candles hold no trade)
IT HOLDS only if BOTH binance and kraken give a Sharpe of at least 0.5 after 9.5 bps and funding AND both still earn (Sharpe above 0) one bar, 15 minutes, late. Shown beside, not judged: 12, 15 and 20 bps.
In kraken_trades a candle without a trade repeats the last price (volume 0). It is a missing bar here: the last price stays for the signal, and a trade decided there WAITS for the next candle that traded
(fast.judge: "a coin with no bar keeps its position"). Their share is printed.
Expected: lower than to 2021 (1.69; the best of 23 tries at the time), Kraken lower than Binance (thinner). Its weak point is the cost: gone at 20 bps to 2021.
Why this can't leak: the rule is frozen in minutes.py; days before 2022 only warm it up; nothing after 2026-08-31 is fetched or kept."""
import io, json, os, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import crowd as K, minutes as M, fetch_binance_daily as B; fast = K.fast; CACHE = Path(os.environ["STUDY_CACHE"]); NAME = "crowd_panic_worst15"; END = pd.Timestamp(fast.END + " 23:59")
def month(k):
    z = zipfile.ZipFile(io.BytesIO(B.get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()]; t = d[0].astype("int64"); t = t.where(t < 10 ** 14, t // 1000)
    return pd.DataFrame({"t": pd.to_datetime(t, unit="ms").dt.floor("15min"), "coin": k.split("/")[4][:-4], "close": d[4].astype(float)})
def binance():
    f = CACHE / "late_binance.pkl"
    if not f.exists():
        with ThreadPoolExecutor(16) as ex:
            keys = [k for ks in ex.map(lambda c: B.ls(f"data/spot/monthly/klines/{c}USDT/15m/"), fast.COINS) for k in ks if k.endswith(".zip") and "2022-01" <= k[-11:-4] <= "2026-08"]; new = pd.concat(ex.map(month, keys))
        new.drop_duplicates(["t", "coin"], keep="last").pivot(index="t", columns="coin", values="close").sort_index()[:END].to_pickle(f)
    return pd.read_pickle(f)
def page(u):
    for i in range(6):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read())
        except urllib.error.HTTPError as e:
            if e.code in (400, 404): return {}
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    raise err
def kraken_coin(c, kind):
    f = CACHE / f"late_kraken_{kind}_{c}.pkl"
    if f.exists(): return pd.read_pickle(f)
    t, end, out = int(pd.Timestamp("2022-01-01").timestamp()), int(END.timestamp()), {}
    while t < end:
        p = page(f"https://futures.kraken.com/api/charts/v1/{kind}/PF_{'XBT' if c == 'BTC' else c}USD/15m?from={t}&to={end}"); g = p.get("candles") or []
        for x in g: out[x["time"] // 1000] = (float(x["close"]), float(x.get("volume") or 0))
        if not g or not p.get("more_candles") or g[-1]["time"] // 1000 + 900 <= t: break
        t = g[-1]["time"] // 1000 + 900
    d = pd.DataFrame.from_dict(out, orient="index", columns=["close", "volume"]).sort_index(); d.index = pd.to_datetime(d.index, unit="s"); d = d[:END]; d.to_pickle(f); return d
def kraken(kind):
    with ThreadPoolExecutor(6) as ex: G = dict(zip(fast.COINS, ex.map(lambda c: kraken_coin(c, kind), fast.COINS)))
    return {c: d for c, d in G.items() if len(d)}
def show(px):
    pos = M.worst(px, 4); j = fast.judge(pos, px, NAME, save=False, verbose=False); h, r, g, c, f, t, n = fast.run(pos, px); D = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); d = D(g) - D(f); u = D(t)
    j["at other costs"] = {b: fast.sh(d - u * b / 1e4) for b in (12, 15, 20)}; j["days with a position"] = int((h.abs().sum(axis=1).resample("D").sum() > 0).sum()); return j, (d - u * fast.COST).rename(NAME)
if __name__ == "__main__":
    old = pd.read_pickle(CACHE / "quarters.pkl")["close"].reindex(columns=fast.COINS).dropna(axis=1, how="all"); w = sys.argv[1:]
    if w == ["dry"]:
        px = fast.panel_from(old, "15min"); px["from"] = "2021-01-01"; j, _ = show(px); was = json.loads((K.HERE / "near.json").read_text())["as is"]["years"]["2021"]; print("2021: Sharpe here", j["as decided"]["sharpe"], "| minutes.py", was, "| other costs", j["at other costs"])
        C = px["close"]["2021":].copy(); hole = np.random.default_rng(1).random(C.shape) < .2; q = {"close": C.mask(hole), "bar": "15min", "from": None}; h = fast.run(M.worst(q, 4), q)[0]; moved = h.diff().shift(-1).abs().fillna(0) > 1e-12
        last = q["close"][::-1].ffill()[::-1].notna(); print("a fifth of the bars emptied: trades", int(moved.sum().sum()), "| made on an empty bar", int((moved & q["close"].isna() & last).sum().sum()))
    elif w == ["count"]:
        b = binance(); k, m = kraken("trade"), kraken("mark"); print("binance: coins", b.shape[1], "bars", int(b.notna().sum().sum()), b.index[0], b.index[-1]); print("kraken: coins, trades", len(k), "mark", len(m), "| missing", sorted(set(fast.COINS) - set(m)))
        for kind, c, d in [("trade", c, d) for c, d in k.items()] + [("mark", c, d) for c, d in m.items()]: print(f"  {kind} {c:5s} from {d.index[0]} to {d.index[-1]} | bars {len(d)} | absent {len(pd.date_range(d.index[0], d.index[-1], freq='15min')) - len(d)} | " + (f"without a trade {100 * (d.volume <= 0).mean():.1f} %" if kind == "trade" else f"not above 0: {int((~(d.close > 0)).sum())}"))
    elif w == ["read", "--study-said-yes"]:
        b, k, m = binance(), kraken("trade"), kraken("mark"); f = fast.HERE / "final_reads" / f"{NAME}.json"; f.parent.mkdir(exist_ok=True); assert not f.exists(), f"already read ({f})"
        f.write_text(json.dumps({"name": NAME, "bar": "15min", "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n"); out = {}; S = []
        KC = pd.DataFrame({c: d.close.where(d.volume > 0) for c, d in k.items()}).asfreq("15min"); MC = pd.DataFrame({c: d.close.where(d.close > 0) for c, d in m.items()}).asfreq("15min"); BC = pd.concat([old, b]).sort_index().reindex(columns=fast.COINS).dropna(axis=1, how="all").asfreq("15min")
        for v, C in (("binance", BC), ("kraken", MC), ("kraken_trades", KC)): out[v], s = show({"close": C, "bar": "15min", "from": fast.FIRST, "read": "2022 on, once"}); S.append(s.rename(v))
        good = {v: o["as decided"]["sharpe"] >= .5 and o["1 bar late"]["sharpe"] > 0 for v, o in out.items() if v != "kraken_trades"}; out["holds"] = all(good.values()); out["each"] = good
        (K.HERE / "final.json").write_text(json.dumps(out, indent=1) + "\n"); pd.concat(S, axis=1).to_csv(K.HERE / "final_daily.csv.gz", float_format="%.8g"); print(json.dumps(out, indent=1))
    else: sys.exit("dry | count | read --study-said-yes")
