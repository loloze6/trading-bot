"""Part 3 of RUN.md: funding, what Kraken lists, what an order costs, coins removed.   VENV_PYTHON -W ignore opposites/costs.py run | books   -> opposites/tables/costs.json, kraken_books.csv
Why this can't leak: costs and listing dates only; funding of each day on its day; nothing after 2026-08-31 but today's order books (a cost, no gain)."""
import json, sys, time, urllib.request; from concurrent.futures import ThreadPoolExecutor; import numpy as np, pandas as pd, one_coin as o, pair as p
h = o.h; D1 = o.D1; Z = p.Z; ask = lambda u: json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60))
def contracts(names):
    I = ask("https://futures.kraken.com/derivatives/api/v3/instruments")["instruments"]; return {i["base"]: (i["symbol"], i["openingDate"][:10]) for i in I if i["symbol"].startswith("PF_") and i["symbol"].endswith("USD") and i["base"] in names}
def members(PC, PV):
    D = {n: o.months(PC, PV, lo, hi, "2022-01-01", "2026-08-01") for n, (lo, hi) in o.LISTS.items()}; return D
def books():
    PC, PV, *_ = h.tables(); d = members(PC, PV); z = pd.concat([d["places 1 to 60"].assign(l="1 to 60"), d["places 101 to 160"].assign(l="101 to 160")]); z = z[z.month == "2026-08-01"]; K = contracts({h.base(c) for c in z.coin}); R = []
    for k in range(3):
        def one(b):
            x = ask(f"https://futures.kraken.com/derivatives/api/v3/orderbook?symbol={K[b][0]}")["orderBook"]; bid, a = sorted(x["bids"], reverse=True), sorted(x["asks"]); assert a[0][0] > bid[0][0]; mid = (bid[0][0] + a[0][0]) / 2; need, got, cash = 250., 0., 0.
            for px, q in bid:
                t = min(q, (need - cash) / px); got += t; cash += t * px
                if cash >= need - 1e-9: break
            return b, 1e4 * (1 - cash / got / mid) if cash >= need - 1e-6 else np.nan
        with ThreadPoolExecutor(4) as ex: R += [(k, *r) for r in ex.map(one, sorted(K))]
        if k < 2: time.sleep(300)
    q = pd.DataFrame(R, columns=["picture", "coin", "bps"]).groupby("coin").bps.agg(["mean", "count"]); z = z.assign(base=z.coin.map(h.base)).drop_duplicates("base").set_index("base").join(q, how="inner"); z["asked by the scale"] = 1e4 * z.rate; z["cost a side now, fee in"] = 5 + z["mean"]; z[["l", "place", "asked by the scale", "cost a side now, fee in", "count"]].round(1).to_csv(o.H / "tables/kraken_books.csv"); print(z.groupby("l")[["asked by the scale", "cost a side now, fee in"]].describe().round(1).T.to_string()); print(z.nlargest(8, "mean")[["place", "mean"]].round(1).to_string())
def run():
    PC, PV, SC, SV, F = h.tables(); D = members(PC, PV); full = PC.ffill(); out = {}
    def side(d):
        """day x coin: funding received by the shorts, shares of the account."""
        P = []
        for m, g in d.groupby("month"): t = pd.date_range(m, min(m + pd.offsets.MonthEnd(0), Z)); P.append((F.reindex(index=t, columns=g.coin).fillna(0) * g.s.iloc[0]).stack())
        return pd.concat(P)
    for n, d in D.items():
        x = side(d); day = x.groupby(level=0).sum(); w = day.rolling(7).sum().iloc[6::7]; r = (full.pct_change()).reindex(day.index); c = x.groupby(level=1).sum().sort_values(); y = len(day) / 365; ret = pd.concat([r.loc[m:min(m + pd.offsets.MonthEnd(0), Z), g.coin].mean(axis=1) for m, g in d.groupby("month")]); rw = ret.rolling(7).sum().reindex(w.index); q = pd.qcut(rw, 5, labels=["fell most", "2", "3", "4", "rose most"]); b = 1200 * 0 + F.BTCUSDT.reindex(day.index).fillna(0)
        out[f"funding, {n}"] = {"sold side received, points a year, by year": {int(k): round(100 * float(v.sum()) / len(v) * 365, 1) for k, v in day.groupby(day.index.year)}, "all": round(100 * float(day.sum()) / y, 1), "bitcoin held paid, by year": {int(k): round(100 * float(v.sum()) / len(v) * 365, 1) for k, v in b.groupby(b.index.year)}, "worst weeks, points": [f"{str(t.date())} {100 * v:.2f}" for t, v in w.nsmallest(4).items()], "ten dearest coins, points a year": [round(100 * float(c.head(10).sum()) / y, 1), [f"{h.base(k)} {100 * v:.2f}" for k, v in c.head(10).items()]], "all others": round(100 * float(c.iloc[10:].sum()) / y, 1), "by the week of the sold coins, points a year": {k: round(100 * float(v.mean()) * 365 / 7, 1) for k, v in w.groupby(q)}}
    names = {h.base(c) for d in D.values() for c in d.coin} | {"BTC"}; K = contracts(names); open_ = lambda c, m: K.get(h.base(c), (0, "9"))[1] <= str(m.date())
    for d in D.values(): d["kraken"] = [open_(c, m) for c, m in zip(d.coin, d.month)]
    out["on Kraken that day, of 100 coins of the list"] = {n: {int(y): round(100 * float(g.kraken.mean())) for y, g in d.groupby(d.month.dt.year)} for n, d in D.items()}; out["contracts found by name"] = [len(K), len(names)]
    # Kraken's own funding, the same coins and days as Binance's
    s = D["places 1 to 60"]; s = s[(s.month >= "2026-01-01") & s.kraken]; got = {}
    def kf(c):
        for i in range(5):
            try: x = ask(f"https://futures.kraken.com/derivatives/api/v3/historical-funding-rates?symbol={K[h.base(c)][0]}")["rates"]; break
            except Exception: time.sleep(3 + 3 * i)
        else: return c, None
        v = pd.Series({r["timestamp"][:13]: r["relativeFundingRate"] for r in x if r["timestamp"][:10] <= "2026-08-31" and r.get("relativeFundingRate") is not None}, dtype=float); return c, v.groupby(lambda k: k[:10]).sum()
    with ThreadPoolExecutor(3) as ex: got = dict(ex.map(kf, sorted(set(s.coin) | {"BTCUSDT"})))
    a = b_ = n_ = 0.
    for m, g in s.groupby("month"):
        t = [str(v.date()) for v in pd.date_range(m, min(m + pd.offsets.MonthEnd(0), Z))]
        for c in g.coin:
            v = got.get(c)
            if v is None: continue
            v = v.reindex(t); u = F[c].reindex(pd.to_datetime(t)).to_numpy(); ok = v.notna().to_numpy() & ~np.isnan(u); a += v.to_numpy()[ok].sum(); b_ += u[ok].sum(); n_ += ok.sum()
    bt = got["BTCUSDT"]; bt = bt[bt.index >= "2026-01-01"]; out["funding 2026-01 to 08, the same coins and days, % a year received by a short: Kraken, Binance, coin-days"] = [round(36500 * a / n_, 1), round(36500 * b_ / n_, 1), int(n_)]; out["bitcoin the same: Kraken, Binance"] = [round(36500 * float(bt.mean()), 1), round(36500 * float(F.BTCUSDT.reindex(pd.to_datetime(bt.index)).mean()), 1)]
    # the opposite with Kraken's coins only
    B = pd.read_csv("/root/opposites/bot_days.csv.gz", parse_dates=["day"]); g = B[B.book == "replay"].set_index("day").gain_our_cost; bot = g.reindex(pd.date_range(g.index[0], Z)).fillna(0); keepC = PC.copy()
    for n, (lo, hi) in {"60 most traded": (0, 60), "places 1 to 200": (0, 200), "places 101 to 160": (100, 160)}.items():
        X = kraken_days(PC, PV, F, lo, hi, open_); u = p.both(bot, X.net, .25); out[f"on Kraken's coins only, {n}, a quarter of the risk"] = {"coins, middle by year": {int(y): int(v.median()) for y, v in X.coins.groupby(X.index.year)}, **{k: {i: v[i] for i in ("bot", "opposite", "pair", "pair less bot")} for k, v in p.read(u).items()}}
    # removed while sold
    gone = {}
    for n, d in D.items():
        last = {c: PC[c].last_valid_index() for c in d.coin.unique()}; R = []
        for m, c, sh in d[["month", "coin", "s"]].itertuples(index=False):
            e = min(m + pd.offsets.MonthEnd(0), Z)
            if last[c] < e and last[c] < Z: q = PC[c].ffill(); L = last[c]; end = q[L]; R.append((h.base(c), str(L.date()), end / q[m - D1] - 1, end / q[L - 7 * D1] - 1, end / q[L - 30 * D1] - 1, float(F[c][L - 6 * D1:L].sum()) if c in F else np.nan, sh))
        R = pd.DataFrame(R, columns=["coin", "last day", "from the month's start", "in 7 days", "in 30 days", "funding received in the last 7 days", "s"]); gone[n] = {"removed while sold": len(R), "of coin-months": len(d), "middle move: month, 7 days, 30 days, %": [round(100 * float(R[k].median())) for k in ("from the month's start", "in 7 days", "in 30 days")], "ended above the month's start": int((R["from the month's start"] > 0).sum()), "middle funding received in the last 7 days, %": round(100 * float(R["funding received in the last 7 days"].median()), 2), "worst": R.nlargest(3, "from the month's start")[["coin", "last day", "from the month's start"]].round(2).values.tolist(), "gain of the shorts in their last month, points of the account in all": round(-100 * float((R.s * R["from the month's start"]).sum()), 2)}
    out["coins removed"] = gone; (o.H / "tables/costs.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in out.items(): print("\n##", k); [print("  ", a, ":", b) for a, b in v.items()] if isinstance(v, dict) else print("  ", v)
def kraken_days(PC, PV, F, lo, hi, open_):
    """pair.daily on a list kept to the coins with a contract open at the month's start: their other months are blanked in the ranking's result, not in the ranking."""
    out = []; month = pd.date_range("2022-01-01", "2026-08-01", freq="MS"); C0 = PC[[c for c in PC if h.base(c) not in o.NOT]]
    for m in month:
        L = o.months(PC, PV, lo, hi, m, m, 1); L = [c for c in L.coin if open_(c, m)] if len(L) else []
        if len(L) < 15: continue
        e = min(m + pd.offsets.MonthEnd(0), Z); cols = ["BTCUSDT"] + L; c = PC.loc[m - 95 * D1:e, cols]; v = PV.loc[m - 95 * D1:e, cols]; c = c.copy(); c.iloc[0] = c.bfill().iloc[0]; x = p.daily(c, v, F, 0, 999, m, e, 15); out.append(x)
    return pd.concat(out)
if __name__ == "__main__": {"run": run, "books": books}[sys.argv[1]]()
