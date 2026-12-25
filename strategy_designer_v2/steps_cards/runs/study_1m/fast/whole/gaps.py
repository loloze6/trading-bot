"""Which coin-windows are refused today only because the price file misses a few days, and can the file be repaired?   VENV_PYTHON -W ignore whole/gaps.py   -> whole/gaps.json, whole/gaps_bars.csv, whole/gaps_records.csv
Read only: dates of the price files of the 25 common-record coins, by name; Kraken's own public list of trades (its numbers follow one another) for each missing day; the old common records' XRP rows. No file of trading-bot/ is written: the bars rebuilt are a proposal.
1 refused windows, daily, 4-hour and hourly files, spot; the same on the joined prices; one-day holes, which the rule ignores, beside. 2 for each missing day: did the exchange trade? 3 XRP, 10 to 13 May 2022, and BTC, 31 March 2024: hourly and daily bars rebuilt from the trades; the hours our file HAS must come back the same. 4 the records that ran XRP window 20.
Why this can't leak: finished days, counted and rebuilt as the exchange printed them; nothing is chosen from a gain."""
import csv, datetime as dt, json, sys, time, urllib.request; from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; REPO = S.parents[1]; sys.path[:0] = [str(S / p) for p in ("orchestration/common_record/helper", "../../live_preparation/coin_choice/helper", "common")]
import common_record as cr, backtest as bt, coins as cn
W = json.loads(cn.WINDOWS.read_text()); COINS = cn.common_record_coins(); assert not {"ICP", "CVX", "QNT", "MANA"} & set(COINS); SPOT = REPO / "trading-bot/local_data"; OUT = {}
def holes(folder):
    R = []
    for c in COINS:
        d = cn.dates(c, folder)
        for bar in ("1d", "4h", "1h"):
            p = d if bar == "1d" else sorted({x.date() for x in cn.bar_periods(c, bar, folder) or []})
            for k, w in enumerate(W, 1):
                s, e = w["test"]["start"], w["test"]["end"]
                if dt.date.fromisoformat(s) < d[0] + dt.timedelta(days=90): continue
                have = set(p); m = [str(x)[:10] for x in pd.date_range(s, e) if x.date() not in have]
                if m: R.append({"coin": c, "bar": bar, "window": k, "from": s, "to": e, "days missing": m if len(m) < 8 else f"{len(m)} from {m[0]} to {m[-1]}", "share of the window, of 100": round(100 * len(m) / len(pd.date_range(s, e)), 1), "refused": cn.longest_hole(p, s, e) > cn.HOLE_DAYS})
    return R
def get(pair, since, n=1000):
    for i in range(9):
        try: r = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://api.kraken.com/0/public/Trades?pair={pair}&since={since}&count={n}", headers={"User-Agent": "research-client"}), timeout=60).read())
        except Exception: time.sleep(5 * (i + 1)); continue
        if not r["error"]: time.sleep(1.1); return next(v for k, v in r["result"].items() if k != "last"), r["result"]["last"]
        time.sleep(5 * (i + 1))
    raise RuntimeError(pair)
ts = lambda s: int(pd.Timestamp(s).timestamp())
def rebuilt(c, pair, a, b):
    T, cur = {}, ts(a)
    while True:
        r, last = get(pair, cur); T |= {x[6]: (float(x[0]), float(x[1]), x[2]) for x in r if x[2] < ts(b)}
        if not r or r[-1][2] >= ts(b) or len(r) < 2: break
        cur = last
    ids = np.array(sorted(T)); q = pd.DataFrame([T[i] for i in ids], columns=["p", "v", "t"]); q["t"] = pd.to_datetime(q.t, unit="s"); q = q.set_index("t"); q["q"] = q.p * q.v; o = {"trades": len(ids), "numbers skipped": int((np.diff(ids) - 1).sum())}; B = {}
    for bar in ("1h", "1d"):
        g = q.resample(bar); n = pd.DataFrame({"open": g.p.first(), "high": g.p.max(), "low": g.p.min(), "close": g.p.last(), "volume": g.v.sum(), "number_of_trades": g.p.count()}); f = pd.read_csv(SPOT / f"kraken_{c}USD_{bar}.csv", parse_dates=["timestamp"]).set_index("timestamp")[list(n)].reindex(n.index); there = f.close.notna(); gap = (n[there] / f[there] - 1).abs(); o[bar] = {"bars": len(n), "ours has": int(there.sum()), "largest gap where ours has, of 100": {k: round(100 * float(gap[k].max()), 4) for k in n} if there.any() else None, "missing in ours": [str(x) for x in n.index[~there]][:3] + ["..."] * int((~there).sum() > 3), "how many missing": int((~there).sum())}; B[bar] = n.assign(ours=there, coin=c, bar=bar)
    return o, pd.concat(B.values())
if __name__ == "__main__":
    sp = holes(SPOT); OUT["refused, spot files"] = [x for x in sp if x["refused"]]; OUT["one-day holes, not refused, daily files"] = [x for x in sp if not x["refused"] and x["bar"] == "1d"]; J = SPOT / "joined"; OUT["refused, joined files"] = [x for x in holes(J) if x["refused"]] if J.exists() else "no joined files here"
    P = {"BTC": "XBTUSD"}; A = {}
    for c, day in sorted({(x["coin"], q) for x in sp if isinstance(x["days missing"], list) for q in x["days missing"]}): r, _ = get(P.get(c, c + "USD"), ts(day), 1); z, _ = get(P.get(c, c + "USD"), ts(day) + 86400, 1); A[f"{c} {day}"] = {"trades that day, by their numbers": int(z[0][6] - r[0][6]), "first trade from that day on": str(pd.Timestamp(r[0][2], unit="s"))[:19]}
    OUT["did the exchange trade?"] = A; B = []
    for c, a, b in (("XRP", "2022-05-10", "2022-05-14"), ("BTC", "2024-03-31", "2024-04-01")): o, x = rebuilt(c, P.get(c, c + "USD"), a, b); OUT[f"rebuilt from trades, {c}, {a} to {b}"] = o; B.append(x)
    pd.concat(B).rename_axis("timestamp").round(8).to_csv(H / "gaps_bars.csv"); R = []
    for b in json.loads(cr.REGISTER.read_text()):
        d = cr.folders(b["run"], S)["backtests"] / b["id"] / "chart_bars.csv.gz"
        if not d.exists(): continue
        x = pd.read_csv(d, usecols=["coin", "window", "timestamp"]); has = bool(((x.coin == "XRPUSD") & (x.window == "w20")).any()); r = {"key": b["key"], "bar": b.get("bar"), "ran it": has}
        if has: y = bt.book_days(d.parent, ["XRP"]); y = y[y.window == "w20"]; h = y.prev_pos.fillna(0) != 0; g = y[y.day == "2022-05-13"]; r |= {"days held": int(h.sum()), "gain in the window %": round(100 * float((1 + y.ret).prod() - 1), 2), "held over the gap": bool(len(g) and (g.prev_pos.fillna(0) != 0).any()), "gain on 13 May %": round(100 * float(g.ret.sum()), 2)}
        R.append(r)
    R = pd.DataFrame(R); R.to_csv(H / "gaps_records.csv", index=False); y = R[R["ran it"]]; h = y[y["days held"] > 0]; k = h["gain in the window %"]
    OUT["records"] = {"read": len(R), "ran XRP window 20": len(y), "by bar": y.bar.value_counts().to_dict(), "left it out": int((~R["ran it"]).sum()), "held XRP there": len(h), "their gain on XRP in the window %: middle, least, most, above 0": [round(float(k.median()), 1), float(k.min()), float(k.max()), int((k > 0).sum())], "held over the missing days": int(h["held over the gap"].sum()), "their gain on the first day after %: middle, least, most": [round(float(h[h["held over the gap"] == True]["gain on 13 May %"].agg(f)), 1) for f in ("median", "min", "max")]}
    (H / "gaps.json").write_text(json.dumps(OUT, indent=1) + "\n"); print(json.dumps(OUT, indent=1))
