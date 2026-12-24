"""Correction of ONE line of the reading already made (asked by the study session, 2026-12-24): "Kraken, first trade after the signal". Same positions, nothing taught, nothing else computed.
  VENV_PYTHON first_trade.py fetch     Kraken Futures' one-minute TRADE candles, for each coin and hour the close of the first minute with a volume; resumes -> LEARN_CACHE/first_trade/<coin>.pkl. Counts only are printed
  VENV_PYTHON first_trade.py correct   -> tables/first_trade.json, .md: old and new side by side
THE FAULT (direction 11, lag/RUN.md; checked here: 168 of 168 hours on BTC and ADA): a Kraken Futures trade candle OPENS at the close of the candle before. The next hour's open, which the line used, is the last trade BEFORE the signal.
THE REPAIR: the close of the first later minute with a volume, inside the hour that follows the signal; none in that hour: no price, the position waits (as the line always said). Before a coin's switch to Futures (2022-03 or later) the
joined prices are Kraken spot's, whose open is a first trade: unchanged. The old line also took an hour as silent by SPOT's volume, which the joined files keep after the switch; the new one goes by the Futures' own.
PROOF: positions come from tables/final_changes.csv.gz (the reading's own); with the old prices they must give the old line back in every figure, or nothing is written.
WRITTEN BEFORE: this line never decided anything and does not now; the mark stays the judge; the verdict (holds, weakly) does not reopen whatever comes out. EXPECTED: nearer to the mark's 1.13 than to 0.46.
Why this can't leak: a fill is a trade after the hour's close at which the position was decided; nothing after 2026-08-31 is asked for."""
import gzip, json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import walk as W, fast, signals as S, figures as G
sys.path.insert(0, str(fast.cs.LOCAL.parent)); from tools import join_kraken_prices as J
D = S.CACHE / "first_trade"; LAST = pd.Timestamp("2026-08-31 23:59"); COSTS = (9.5, 12, 15, 20)
def switch(c): d = J.join_day(J.futures_rows(f"{c}USD", fast.cs.LOCAL)[0]); return None if d is None else pd.Timestamp(d)
def piece(a):
    c, t = a; s = "XBT" if c == "BTC" else c; e = min(t + pd.Timedelta(minutes=1999), LAST); u = f"https://futures.kraken.com/api/charts/v1/trade/PF_{s}USD/1m?from={int(t.timestamp())}&to={int(e.timestamp()) + 59}"
    for i in range(6):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client", "Accept-Encoding": "gzip"}), timeout=60); b = r.read(); d = json.loads(gzip.decompress(b) if r.headers.get("Content-Encoding") == "gzip" else b); break
        except Exception as x: err = x; time.sleep(2 ** i)
    else: raise err
    assert not d.get("more_candles"), a; k = d["candles"]; return len(k), [(x["time"], float(x["close"])) for x in k if float(x["volume"]) > 0]
def fetch():
    D.mkdir(exist_ok=True)
    with ThreadPoolExecutor(12) as ex:
        for c in fast.COINS:
            f = D / f"{c}.pkl"
            if f.exists(): continue
            a = switch(c); got = list(ex.map(piece, [(c, t) for t in pd.date_range(a, LAST, freq="2000min")])); m = pd.DataFrame([y for _, v in got for y in v], columns=["t", "p"]); m["t"] = pd.to_datetime(m.t, unit="ms"); m = m.drop_duplicates("t").sort_values("t"); m = m[m.t <= LAST]; h = m.groupby(m.t.dt.floor("h")).first(); h["minute"] = h.t.dt.minute; h[["p", "minute"]].to_pickle(f)
            print(c, "from", a.date(), "minutes", sum(n for n, _ in got), "with a trade", len(m), "| hours with a trade", len(h), "of", len(pd.date_range(a, LAST, freq="h")), flush=True)
def joined(col):      # as fast.panel reads it for the reading; fast.panel(final=) refuses a second time, rightly: this corrects a line, it reads nothing new
    o = {}
    for c in fast.COINS: d = pd.read_csv(fast.cs.LOCAL / f"joined/kraken_{c}USD_1h.csv", usecols=["timestamp", "volume", col]); d.index = pd.to_datetime(d.timestamp); d = d[~d.index.duplicated()]; o[c] = d[d.index[0] + pd.Timedelta("90D"):fast.END + " 23:59"][[col, "volume"]]
    return tuple(pd.DataFrame({c: v[k] for c, v in o.items()}).asfreq("h")["2016":] for k in (col, "volume"))
def correct():
    q = pd.read_csv(W.RES / "final_changes.csv.gz", parse_dates=["known_at"]); q["t"] = q.known_at - pd.Timedelta("1h"); op, vo = joined("open"); cl, _ = joined("close"); ix = op["2017":].index; P = q.pivot(index="t", columns="coin", values="way").reindex(ix).ffill().fillna(0).reindex(columns=fast.COINS, fill_value=0); frm = {"bar": "1h", "from": fast.FIRST, "read": "a line of the reading, corrected"}
    old = G.first_trade({"open": op.where(vo > 0), "close": cl})["2017":]; was = json.loads((W.RES / "final.json").read_text())["candidate | Kraken, first trade after"]; again = json.loads(json.dumps(G.figures(P, {**frm, "close": old}, COSTS))); assert again == was, (again, was); print("the old line is given back exactly")
    new = old.copy(); silent = {}; late = []
    for c in fast.COINS:
        a = switch(c); h = pd.read_pickle(D / f"{c}.pkl"); s = h.p.set_axis(h.index - pd.Timedelta("1h")).reindex(new.index); z = new.index >= a - pd.Timedelta("1h"); new.loc[z, c] = s[z]; k = s[z & (new.index >= fast.FIRST)]; silent[c] = k.isna(); late.append(h.minute)
    si = pd.DataFrame(silent); out = {"old: last trade BEFORE the signal": was, "new: first trade after it": G.figures(P, {**frm, "close": new}, COSTS), "Kraken Futures: hours without a trade, of 100, by year": {int(y): round(100 * float(v.stack().mean()), 1) for y, v in si.groupby(si.index.year)}, "minutes from the signal to the end of the minute of that trade: middle, 9 in 10 under": [int(pd.concat(late).median()) + 1, int(pd.concat(late).quantile(.9)) + 1]}
    out = json.loads(json.dumps(out)); a, b = list(out.values())[:2]; t = "| Kraken, first trade after the signal | 9.5 bps (t) | One hour late | 12 bps | 15 bps | 20 bps | 2022 | 2023 | 2024 | 2025 | 2026 to Aug |\n|" + "---|" * 11 + "\n" + "\n".join(f"| {n} | {v['9.5 bps']} ({v['t']}) | {v['9.5 bps, late']} | {v['12 bps']} | {v['15 bps']} | {v['20 bps']} | " + " | ".join(str(v["by year"][str(y)]) for y in range(2022, 2027)) + " |" for n, v in (("as published: in truth the last trade BEFORE it", a), ("**corrected**", b))) + "\n"; (W.RES / "first_trade.json").write_text(json.dumps(out, indent=1) + "\n"); (W.RES / "first_trade.md").write_text(t); print(t); print({k: v for k, v in list(out.items())[2:]})
if __name__ == "__main__": fetch() if sys.argv[1] == "fetch" else correct()
