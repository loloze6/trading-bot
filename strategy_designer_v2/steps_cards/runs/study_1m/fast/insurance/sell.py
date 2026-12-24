"""Direction 20, the trade one could have made: sell the insurance at the prices buyers really offered.   DELAY_CACHE=DIR VENV_PYTHON -W ignore insurance/sell.py fetch | test | run
Written before any option price was opened (2026-12-24, 02:15 Paris).
DATA: every quote (best price offered and asked, with its size) of Deribit's options on the FIRST DAY OF EACH MONTH, 2019-04 to 2024-12: Tardis gives these days free, without a key. Deribit's own free trades start in 2024-11 only
 (`common/data/expected_move_size.md`). So one can sell on the 1st only: one sale a month and coin. That is the sample; it is not chosen. No day from 2025 on is asked for.
THE TRADE: on the 1st at 12:00 UTC, sell at the best price OFFERED by a buyer (never the middle), buy at the price ASKED; hold to the expiry, 08:00 UTC; settle on the average price of its last 30 minutes (Binance, as a stand-in for
 Deribit's index). The coin's risk is taken off once a day at 08:00 with the perpetual (and at the sale): the hedge is Black-Scholes' with each option's own expected swing at the sale, never changed. 5 bps + 1 bp of spread a hedge
 trade, usual funding. Deribit's fee: 0.03 % of the coin's price an option, at most 12.5 % of its price; 0.015 % at the expiry on the options that end with a value.
 One unit = options on one coin's worth of money, with that whole sum held as guarantee (no borrowing). Gain in % of that sum. BTC and ETH half and half. Counted in dollars: Deribit's are paid in coins, whose price is taken as hedged.
4 VARIANTS (6 allowed):
  A  30 days: a call and a put at the money. The expiry nearest 30 days between 20 and 45; the strike nearest the price.
  B  7 days: the same, the expiry nearest 7 days between 4 and 11 (one week in four is seen).
  C  30 days, the tail bought back: sell the put 10 % under and the call 10 % over, buy the put 25 % under and the call 25 % over (nearest strikes).
  D  7 days, the tail bought back: 5 % and 15 %.
A leg with no price offered (or asked) at the hour, or a size under 1 BTC / 5 ETH: the month is left out and counted.
THE BAR (rules 4 and 18): on 2022 to 2024, t of the monthly gains 2.5 (4 variants); each of the 3 years above 0; still above 0 when sold one hour later, at 13:00; 2019-04 to 2021 shown beside, 2020-03 with it. Then the
 checker, then the one reading of 2025-26, which these free days would allow. AND, asked by the brief: beside the bot, at an equal worst fall, does it add?
SHOWN: worst day, week, month (between the 1st and the expiry the options are valued by Black-Scholes at their own swing at the sale x the volatility index now / then; before 2021-03 at the sale's: said "valued", not traded);
 2020-03, 2021-05, 2022-06, 2022-11; the part of the gain that comes from the hedge's costs; what is left with half the difference between bid and ask instead of all of it; longest run of losses.
EXPECTED BY ME: A gains about 1 % of the sum a month before 2022 and half of that after, t near 1.5: fails; the tail bought back costs most of the gain; 2020-03 loses 20 % or more in A.
Why this can't leak: strikes, prices and swing are those quoted at or before the hour of the sale; hedges use the price at their own time; the expiry's price only settles."""
import gzip, io, json, math, re, sys, urllib.request, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
from index import *
import fast
Q = F.CACHE / "quotes"; MONTHS = pd.date_range("2019-04-01", "2024-12-01", freq="MS"); V = {"A": (30, 20, 45, 0, None), "B": (7, 4, 11, 0, None), "C": (30, 20, 45, .10, .25), "D": (7, 4, 11, .05, .15)}; MINSIZE = {"BTC": 1, "ETH": 5}
def day(t):
    """The last quote of every BTC and ETH option at 12:00 and at 13:00."""
    f = Q / f"{t:%Y-%m}.csv"
    if f.exists(): return
    r = urllib.request.urlopen(urllib.request.Request(f"https://datasets.tardis.dev/v1/deribit/quotes/{t:%Y/%m/%d}/OPTIONS.csv.gz", headers={"User-Agent": "research-client"}), timeout=300); keep = {}; cut = [int((t + pd.Timedelta(hours=h)).timestamp() * 1e6) for h in (12, 13)]
    with gzip.open(io.BufferedReader(r, 1 << 20), "rt") as g:
        for x in pd.read_csv(g, chunksize=1_000_000, usecols=["symbol", "timestamp", "ask_amount", "ask_price", "bid_price", "bid_amount"]):
            for h, c in zip((12, 13), cut):
                y = x[x.timestamp <= c].drop_duplicates("symbol", keep="last"); keep.setdefault(h, {}).update({q.symbol: q for q in y.itertuples(index=False)})
            if x.timestamp.min() > cut[1]: break
    d = pd.concat([pd.DataFrame(v.values()).assign(hour=h) for h, v in keep.items()]); d = d[d.symbol.str.match(r"^(BTC|ETH)-\d")]; Q.mkdir(exist_ok=True); tmp = f.with_suffix(".tmp"); d.to_csv(tmp, index=False); tmp.rename(f)
def fetch():
    with ThreadPoolExecutor(6) as ex:
        for t, e in zip(MONTHS, ex.map(lambda t: _try(day, t), MONTHS)):
            if e: print(t.date(), e, flush=True)
    print("days on disk", len(list(Q.glob("*.csv"))), "of", len(MONTHS))
def _try(f, *a):
    for i in range(4):
        try: f(*a); return None
        except Exception as e: err = e
    return str(err)[:200]
N = lambda x: .5 * (1 + math.erf(x / 2 ** .5))
def bs(S, K, T, s, call):
    """Value in dollars, and the hedge (how many coins it moves like)."""
    if T <= 0 or s <= 0: return max(S - K, 0) if call else max(K - S, 0), float(S > K) if call else -float(S < K)
    d = (math.log(S / K) + s * s * T / 2) / (s * T ** .5); return (S * N(d) - K * N(d - s * T ** .5), N(d)) if call else (K * N(s * T ** .5 - d) - S * N(-d), N(d) - 1)
def implied(v, S, K, T, call):
    a, b = .01, 6.
    for _ in range(60): m = (a + b) / 2; a, b = (m, b) if bs(S, K, T, m, call)[0] < v else (a, m)
    return m
def chain(t, c, hour):
    d = pd.read_csv(Q / f"{t:%Y-%m}.csv"); d = d[(d.hour == hour) & d.symbol.str.startswith(c + "-")]; p = d.symbol.str.extract(r"^\w+-(\d+\w+\d+)-(\d+)-([CP])$"); d["exp"] = pd.to_datetime(p[0], format="%d%b%y") + pd.Timedelta("8h"); d["K"], d["call"] = p[1].astype(float), p[2] == "C"; return d[d.K.notna()]
def legs(d, S, t, v, c):
    want, lo, hi, out, wing = V[v]; n = (d.exp - t).dt.total_seconds() / 86400; e = d[(n >= lo) & (n <= hi)]
    if not len(e): return "no expiry"
    x = min(e.exp.unique(), key=lambda q: abs((pd.Timestamp(q) - t).total_seconds() / 86400 - want)); e = e[e.exp == x]; L = []
    for call, away, side in [(True, out, -1), (False, out, -1)] + ([(True, wing, 1), (False, wing, 1)] if wing else []):
        k = S * (1 + away if call else 1 - away); g = e[e.call == call]
        if not len(g): return "no strike"
        o = g.iloc[(g.K - k).abs().argmin()]; bid, ask = o.bid_price, o.ask_price
        if side < 0 and not (bid > 0 and o.bid_amount >= MINSIZE[c]): return "no buyer"
        if side > 0 and not (ask > 0 and o.ask_amount >= MINSIZE[c]): return "no seller"
        mid = (bid + ask) / 2 if bid > 0 and ask > 0 else (bid if side < 0 else ask); L.append({"K": o.K, "call": call, "side": side, "px": (bid if side < 0 else ask) * S, "mid": mid * S})
    if wing and (L[0]["K"] >= L[2]["K"] or L[1]["K"] <= L[3]["K"]): return "strikes meet"
    return pd.Timestamp(x), L
def trade(t, c, v, hour=12, share=1.):
    """One sale: daily gains in % of the coin's worth, from the 1st to the expiry. share: part of the bid-ask difference paid (1 = all)."""
    P = MIN[c]; at = lambda q: float(P[int((q - F.START) / pd.Timedelta("1min"))]); t0 = t + pd.Timedelta(hours=hour); S0 = at(t0); r = legs(chain(t, c, hour), S0, t0, v, c)
    if isinstance(r, str): return r
    exp, L = r; T = lambda q: (exp - q).total_seconds() / 86400 / 365
    for l in L: l["px"] = l["mid"] + share * (l["px"] - l["mid"]); l["iv"] = implied(l["mid"], S0, l["K"], T(t0), l["call"])
    i = int((exp - F.START) / pd.Timedelta("1min")); end = float(np.mean(P[i - 30:i])); fee = sum(min(3e-4 * S0, .125 * l["px"]) for l in L); times = [t0] + [q for q in pd.date_range(t0.normalize() + pd.Timedelta("8h"), exp, freq="D") if q > t0]; dv = DV[c]
    def val(q, S):
        k = dv.asof(q) / dv.asof(t0) if len(dv) and t0 >= dv.index[0] else 1.; return sum(l["side"] * bs(S, l["K"], T(q), l["iv"] * k, l["call"])[0] for l in L)
    hedge = lambda q, S: -sum(l["side"] * bs(S, l["K"], T(q), l["iv"], l["call"])[1] for l in L)
    cash = -sum(l["side"] * l["px"] for l in L) - fee; h = hedge(t0, S0); hc = abs(h) * S0 * 6e-4; out = {}; prev = (val(t0, S0), S0); gain = cash + prev[0] - hc; cost = hc; out[t0] = gain      # the day of the sale: what the spread and fees cost against the middle
    for q in times[1:]:
        S = end if q == exp else at(q); v1 = sum(l["side"] * (max(S - l["K"], 0) if l["call"] else max(l["K"] - S, 0)) for l in L) if q == exp else val(q, S); fr = FUND[c].get(q.normalize(), np.nan); fr = .000237 if np.isnan(fr) else fr; g = v1 - prev[0] + h * (S - prev[1]) - h * prev[1] * fr
        n = 0. if q == exp else hedge(q, S); k = abs(n - h) * S * 6e-4; g -= k; cost += k
        if q == exp: g -= sum(min(1.5e-4 * S, .125 * x) for l in L for x in [max(S - l["K"], 0) if l["call"] else max(l["K"] - S, 0)] if x > 0)
        out[q] = g; h, prev = n, (v1, S)
    s = 100 * pd.Series(out) / S0; return {"month": t, "coin": c, "expiry": exp, "gain": float(s.sum()), "premium": 100 * cash / S0, "hedge cost": 100 * cost / S0, "came": 100 * (end / S0 - 1), "expected swing": 100 * np.mean([l["iv"] for l in L if l["side"] < 0]), "daily": s}
MIN, DV, FUND = {}, {}, {}
def load():
    for c in ("BTC", "ETH"): MIN[c] = np.load(F.CACHE / "spot" / f"{c}.npy", mmap_mode="r"); DV[c] = dvol(c); FUND[c] = fast.cs.funding(pd.date_range("2019-04-01", "2024-12-31"), [c])[c]
def monthly(v, **k):
    R, bad = [], {}
    for t in MONTHS:
        for c in ("BTC", "ETH"):
            x = trade(t, c, v, **k)
            if isinstance(x, str): bad.setdefault(x, []).append(f"{c} {t:%Y-%m}")
            else: R.append(x)
    return pd.DataFrame(R), bad
def say2(g):
    g = g.dropna(); run = b = 0
    for x in g: run = run + 1 if x < 0 else 0; b = max(b, run)
    return {"months": len(g), "gain a month, % of the sum": round(float(g.mean()), 2), "t": round(float(g.mean() / g.std() * len(g) ** .5), 2), "won, of 100": round(100 * float((g > 0).mean())), "middle": round(float(g.median()), 2), "worst": round(float(g.min()), 1), "best": round(float(g.max()), 1), "sharpe": round(float(g.mean() / g.std() * 12 ** .5), 2), "longest run of losses": b}
def run():
    load(); out = {}; bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:"2024-12-31"]; keep = {}
    for v in V:
        R, bad = monthly(v); both = R.pivot(index="month", columns="coin", values="gain").mean(axis=1); late, _ = monthly(v, hour=13); half, _ = monthly(v, share=.5); lt, hf = (x.pivot(index="month", columns="coin", values="gain").mean(axis=1) for x in (late, half)); d = sum(s.groupby(s.index.normalize()).sum().reindex(pd.date_range("2019-04-01", "2024-12-31")).fillna(0) for s in R.daily) / 2; keep[v] = d; m = d.resample("MS").sum(); a = both["2022":]; yrs = {int(y): round(float(g.sum()), 1) for y, g in both.groupby(both.index.year)}
        p = say2(a); ok = p["t"] >= 2.5 and all(yrs[y] > 0 for y in (2022, 2023, 2024)) and lt["2022":].mean() > 0; z = pd.concat({"bot": 100 * bot, "x": d}, axis=1)["2022":].dropna(); u = z / z.std(); o = {"2022 to 2024": p, "PASSES": bool(ok), "2019-04 to 2021": say2(both[:"2021"]), "by year, % of the sum": yrs, "sold an hour later, 2022 to 2024": say2(lt["2022":]), "half the bid-ask difference, 2022 to 2024": say2(hf["2022":]), "by coin, 2022 to 2024": {c: say2(g.set_index("month").gain["2022":]) for c, g in R.groupby("coin")}, "left out": {k: len(x) for k, x in bad.items()}, "left out, which": bad,
             "premium, % of the sum": round(R.premium.mean(), 2), "hedge cost": round(R["hedge cost"].mean(), 2), "worst day, valued": [str(d.idxmin().date()), round(d.min(), 1)], "worst 7 days, valued": [str(d.rolling(7).sum().idxmin().date()), round(d.rolling(7).sum().min(), 1)], "the four storms": {k: [round(float(both.get(pd.Timestamp(k + "-01"), np.nan)), 1), round(float(d[k].min()), 1)] for k in ("2020-03", "2021-05", "2022-06", "2022-11")}, "worst fall, valued, % of the sum": round(float((d.cumsum().cummax() - d.cumsum()).max()), 1),
             "link with the bot, months 2022 to 2024": round(float(m["2022":].corr((100 * bot).resample("MS").sum()["2022":])), 2), "in the months the bot lost, 2022 to 2024": round(float(m["2022":][((100 * bot).resample("MS").sum()["2022":] < 0)].mean()), 2), "beside the bot, sharpe 2022 to 2024": {"bot": fast.sh(z.bot), "alone": fast.sh(z.x), "a quarter of the risk in it": fast.sh(.75 * u.bot + .25 * u.x)}, "distance to 2 % a day": fast.distance(d["2022":] / 100)}
        out[v] = o; print(v, json.dumps(o), flush=True); R.drop(columns="daily").round(3).to_csv(HERE / f"sales_{v}.csv", index=False)
    pd.DataFrame(keep).to_csv(HERE / "daily.csv.gz", float_format="%.5g"); (HERE / "sell.json").write_text(json.dumps(out, indent=1) + "\n")
def test():
    """An option sold at the right price and hedged often earns nothing on a coin whose swing is what was priced; sold 10 points too dear it earns; put and call hold their parity."""
    a, b = bs(100, 90, .1, .8, True)[0], bs(100, 90, .1, .8, False)[0]; assert abs(a - b - 10) < 1e-9; assert abs(implied(a, 100, 90, .1, True) - .8) < 1e-6; r = np.random.default_rng(1)
    for over in (0, .1):
        g = []
        for _ in range(3000):
            n = 30; z = r.normal(-.8 ** 2 / 730, .8 / 365 ** .5, n); S = 100 * np.exp(np.r_[0, np.cumsum(z)]); T = n / 365; cash = 2 * bs(100, 100, T, .8 + over, True)[0]; pnl = cash
            for i in range(n): h = bs(S[i], 100, T - i / 365, .8, True)[1] + bs(S[i], 100, T - i / 365, .8, False)[1]; pnl += h * (S[i + 1] - S[i])
            g.append(pnl - abs(S[-1] - 100))
        print(f"sold {100 * over:.0f} points too dear: average {np.mean(g):.2f} % of the coin, error {np.std(g) / 3000 ** .5:.2f}"); assert abs(np.mean(g) - 2 * (bs(100, 100, 30 / 365, .8 + over, True)[0] - bs(100, 100, 30 / 365, .8, True)[0])) < .3
    print("tests ok")
if __name__ == "__main__": {"fetch": fetch, "test": test, "run": run}[sys.argv[1]]()
