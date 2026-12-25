"""Are two of our price files short where Kraken did trade? A check by own code, asked by the study session (2026-12-25); whole/gaps.py not read before the figures were out.   VENV_PYTHON whole/gaps_check.py trades | bars | scan   -> whole/gaps_check_bars.csv, whole/gaps_check_scan.csv; the reading in GAPS_CHECK.md
trades: Kraken's public trades (api.kraken.com/0/public/Trades, no key), the missing days and 24 hours on each side, every page to the end -> /root/gaps/<coin>.pkl (outside git). bars: hour and day bars from them (open, high, low, close, volume, number), beside trading-bot/local_data for the hours it has.
scan: the 1h and 1d files of the 25 coins of common_record_coins(), by name, to 2026-08-31: each day with no row at all inside the file's range (1d: no row; 1h: no hour), and runs of 6 missing hours or more from 2018 on; for each, the first trade Kraken shows from its start: inside the gap = our file is short, after it = nobody traded (a halt or a quiet coin).
Read only; nothing shared is written. Why this can't leak: past trades, rebuilt bar by bar; nothing chosen."""
import json, sys, time, urllib.request; from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; REPO = H.parents[5]; D = REPO / "trading-bot/local_data"; sys.path.insert(0, str(REPO / "strategy_designer_v2/steps_cards/common")); import coins
O = Path("/root/gaps"); O.mkdir(exist_ok=True); COL = ["open", "high", "low", "close", "volume", "number_of_trades"]; HALF = {"XRP": ("2022-05-09 23:00", "2022-05-14 00:00"), "BTC": ("2024-03-30 00:00", "2024-04-02 00:00")}
def page(c, since, n=1000):
    for i in range(12):
        try: d = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://api.kraken.com/0/public/Trades?pair={'XBT' if c == 'BTC' else 'XDG' if c == 'DOGE' else c}USD&since={since}&count={n}", headers={"User-Agent": "research-client"}), timeout=30).read())
        except Exception as e: d = {"error": [str(e)]}
        if not d["error"]: k = next(x for x in d["result"] if x != "last"); return d["result"][k], int(d["result"]["last"])
        time.sleep(3 + 3 * i)
    raise RuntimeError((c, since, d["error"]))
ns = lambda t: int(pd.Timestamp(t).value)
def trades():
    for c, (a, z) in HALF.items():
        s, R = ns(a) - 1, []
        while True:
            r, last = page(c, s); R += r; time.sleep(1.05)
            if not r or last >= ns(z) or last == s: break
            s = last
        d = pd.DataFrame([x[:3] + [x[6]] for x in R], columns=["p", "q", "t", "id"]).astype({"p": float, "q": float}); d["t"] = pd.to_datetime(d.t, unit="s"); d = d.drop_duplicates("id"); d = d[(d.t >= a) & (d.t < z)]; d.to_pickle(O / f"{c}.pkl"); i = d.id.sort_values(); print(c, len(d), "trades", d.t.min(), d.t.max(), "| trade numbers missing between the first and the last:", int(i.iloc[-1] - i.iloc[0] + 1 - len(i)), flush=True)
def ours(c, b): d = pd.read_csv(D / f"kraken_{c}USD_{b}.csv", usecols=["timestamp", *COL]); d.index = pd.to_datetime(d.pop("timestamp"), format="ISO8601", utc=True).dt.tz_localize(None); return d[:"2026-08-31 23:59"]
def bars():
    out = []
    for c, (a, z) in HALF.items():
        d = pd.read_pickle(O / f"{c}.pkl").sort_values("id").set_index("t")
        for b, f in (("1h", "h"), ("1d", "D")):
            g = d.groupby(d.index.floor(f)); x = pd.DataFrame({"open": g.p.first(), "high": g.p.max(), "low": g.p.min(), "close": g.p.last(), "volume": g.q.sum(), "number_of_trades": g.size()}); x = x[a if f == "h" else pd.Timestamp(a).ceil("D"):]; o = ours(c, b)[a:z]; o = o[o.index < z]; full = pd.date_range(pd.Timestamp(a).ceil(f), z, freq=f, inclusive="left"); miss = full.difference(o.index); j = x.join(o, rsuffix="_o", how="inner")
            print(f"{c} {b}: rebuilt {len(x)} of {len(full)} bars; in our file {len(o)}; missing there {len(miss)}: {miss.min()} to {miss.max()}; traded in all of them: {bool(miss.isin(x.index).all())}; on the {len(j)} shared bars the largest gap: " + ", ".join(f"{k} {float((j[k] / j[k + '_o'] - 1).abs().max()):.2g}" for k in COL)); bad = j[[(abs(j[k] / j[k + "_o"] - 1) > 1e-6).rename(k) for k in COL][0].index.isin(j.index) & (pd.concat([(j[k] / j[k + "_o"] - 1).abs() > 1e-6 for k in COL], axis=1).any(axis=1))]
            if len(bad): print("  shared bars that differ:\n" + bad.round(6).to_string())
            out.append(x.loc[miss.intersection(x.index)].assign(coin=c, bar=b).rename_axis("timestamp").reset_index())
    pd.concat(out)[["coin", "bar", "timestamp", *COL]].to_csv(H / "gaps_check_bars.csv", index=False, float_format="%.10g")
def scan():
    R = []
    for c in coins.common_record_coins():
        for b in ("1d", "1h"):
            i = ours(c, b).index; full = pd.date_range(i.min().ceil("D" if b == "1d" else "h"), i.max(), freq="D" if b == "1d" else "h"); m = pd.Series(full.difference(i)); st = pd.Timedelta("1D" if b == "1d" else "1h")
            if m.empty: R.append((c, b, None, None, 0, "none missing")); continue
            for _, g in m.groupby((m.diff() != st).cumsum()):
                a, z = g.iloc[0], g.iloc[-1] + st; whole = len(pd.date_range(a.ceil("D"), z.floor("D"), inclusive="left")) > 0
                if not (whole or (b == "1h" and a >= pd.Timestamp("2018") and len(g) >= 6)): continue
                r, _ = page(c, ns(a) - 1, 1000); time.sleep(1.05); t = [pd.to_datetime(float(x[2]), unit="s") for x in r]; k = sum(q < z for q in t); R.append((c, b, a, z, len(g), "none traded" if k == 0 else f"TRADED: {k}{'+' if k == len(t) else ''} trades, first {t[0]:%Y-%m-%d %H:%M:%S}"))
        print(c, [x[1:] for x in R if x[0] == c and x[2] is not None and x[2] >= pd.Timestamp("2016") and "TRADED" in x[5]][:6], flush=True)
    d = pd.DataFrame(R, columns=["coin", "file", "from", "to", "bars", "Kraken's trades there"]); d.to_csv(H / "gaps_check_scan.csv", index=False); q = d[d["from"].notna()]; print(q.assign(traded=q["Kraken's trades there"].str.startswith("TRADED"), since2016=q["from"] >= "2016").groupby(["file", "since2016", "traded"]).agg(gaps=("bars", "size"), bars=("bars", "sum")).to_string()); print(q[(q["from"] >= "2016")].to_string())
if __name__ == "__main__": {"trades": trades, "bars": bars, "scan": scan}[sys.argv[1]]()
