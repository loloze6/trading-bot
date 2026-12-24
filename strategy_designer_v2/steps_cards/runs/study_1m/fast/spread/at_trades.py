"""Does a trade cost more at the moments the bot really trades than at random moments?      VENV_PYTHON at_trades.py orders | fetch | read      -> at_trades.json, at_trades_by_coin.csv
Written and committed before the first book of this draw was rebuilt (2026-12-24). A cost only: no gain is computed, in any year.
THE BOT'S ORDERS (`orders`): the replay without hindsight of v28, the strategies held in each window with that window's weights (replay_days.py), from their bar-by-bar records (spot, 25 research coins): change of position
  beyond the price's own drift, at the END of its bar (a daily bar of day D trades at 00:00 of D+1), added over the strategies of a coin and hour: one order, its side, its share of the money (netting.py's rule).
  Checked against bot_positions_from_2022.csv.gz (columns day, coin, bar, traded), which is the same book on joined prices: positions can differ a little, days and sizes must agree in the main.
  LIMIT, found by that check before the draw: the hourly strategies' records hold 16 coins; for ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE the hourly orders (17 % of all the money) are not known by the hour, so they are not drawn:
  these coins are drawn on their daily and 4-hour orders only.
DRAW, seed 1818: orders drawn with a chance proportional to the money traded, with replacement: 1,500 a year in 2022 (from April), 2023, 2024; 400 in 2025 and in 2026 (to 31 August).
BESIDE EACH: the same coin, the same hour, a day drawn at random in the same year (from the coin's first day with an order that year, so it is listed): the RANDOM moment. So a dearer coin or hour is in both and cannot make the ratio.
COST: 5 bps + average price paid beyond the middle, 20 seconds after the hour, for 250 and 2,500 USD, on the bot's side only (a purchase walks the sellers); the random moment on the same side. book.py, 60 seconds each way.
READING: ratio by year = mean cost of the drawn orders / mean cost of their random moments, fee included; the fee apart beside it; error by drawing days again (1,000 times, both sets). Pairs where either book is missing or too
  small are left out and counted. Beside: against by_coin.csv; midnight and the other hours; purchases and sales; the coin's move over the hour before is not read.
RULE, fixed: over 1.1 at 250 USD in a year: the bot's moments ARE dearer there, and the table by coin and year is given for the replay (coins with under 30 pairs in a year take the year's ratio). Under 1.1: the random table stands.
EXPECTED: 1.05 to 1.15 at 250 USD, 1.1 to 1.25 at 2,500: makers step back when prices move.
ADDED after 274 pairs (their partial table was printed by mistake, nothing was changed for it): a minute Kraken's server cannot serve (504 on four tries; the first was ETH, 2025-01-01 01:00) leaves its pair out, counted apart.
NOT SEEN: how far the price ran in the 20 seconds before the order leaves (the delay's cost, measured in fast/delay); orders cut in pieces.
Why this can't leak: the orders come from finished records of the past; nothing is chosen on what is found."""
import gzip, json, os, random, sys, time; from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd, book
RAW = Path("/root/spread/at_trades.jsonl"); ORD = Path("/root/spread/orders.csv.gz"); N = {2022: 1500, 2023: 1500, 2024: 1500, 2025: 400, 2026: 400}; ST = book.HERE.parents[1]
def signed(k):
    import replay_days as rd; r = rd.jr.ROWS[k]; b = pd.read_csv(rd.jr.up.record_dir(r) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]); b = b[b.coin.isin([c + "USD" for c in rd.cn.common_record_coins()])].sort_values(["coin", "window", "timestamp"])
    t = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None); g = b.groupby(["coin", "window"]); p = b.position.fillna(0); q = g.position.shift(1).fillna(0); tr = p - q * (1 + g.close.pct_change().fillna(0)) / (1 + g.value.pct_change().fillna(0))
    s = pd.DataFrame({"coin": b.coin.str.removesuffix("USD"), "day": t.dt.normalize(), "t": t + pd.Timedelta(hours={"1d": 24, "4h": 4, "1h": 1}[r["bar"]]), "bar": r["bar"], "tr": tr}); return k, s[(s.tr.abs() > 1e-9) & (s.day >= "2022-01-01")]
def orders():
    os.environ.setdefault("STUDY_CACHE", "/root/study_cache/replay"); sys.path.insert(0, str(ST)); import replay_days as rd; jr = rd.jr
    held = {int(k): v for k, v in json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items() if int(k) >= 18}; W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text())
    with ProcessPoolExecutor(3) as ex: D = dict(ex.map(signed, sorted({h for v in held.values() for h in v})))
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); out = []
    for k, hs in held.items():
        for h, v in jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls).items(): x = D[h]; x = x[(x.day >= W[k]["test"]["start"]) & (x.day <= W[k]["test"]["end"])]; out.append(x.assign(tr=x.tr * v))
    x = pd.concat(out); a = x.assign(tr=x.tr.abs()).groupby(["day", "coin", "bar"]).tr.sum(); P = pd.read_csv(ST / "fast/bot_positions_from_2022.csv.gz", usecols=["day", "coin", "bar", "traded"], parse_dates=["day"]).set_index(["day", "coin", "bar"]).traded
    j = pd.concat([a, P], axis=1).fillna(0); j.columns = ["mine", "file"]; print("days", x.day.min(), x.day.max())
    j = j[(j.index.get_level_values("bar") != "1h") | ~j.index.get_level_values("coin").isin("ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE".split())]
    for b, g in j.groupby(level="bar"): print(b, "traded, mine and file (hourly: 16 coins)", g.sum().round(1).to_dict(), "correlation by coin-day", round(g.corr().iloc[0, 1], 3))
    n = x.groupby(["t", "coin"]).tr.sum(); print("sent / charged", round(float(n.abs().sum() / a.sum()), 3)); n = n[n.abs() > 1e-9].reset_index(); n.to_csv(ORD, index=False, float_format="%.6g"); print(len(n), "orders;", n.groupby(n.t.dt.year).tr.apply(lambda v: round(float(v.abs().sum()), 1)).to_dict(), "at midnight, of the money", round(float(n.tr.abs()[n.t.dt.hour == 0].sum() / n.tr.abs().sum()), 2))
def plan():
    o = pd.read_csv(ORD, parse_dates=["t"]); o = o[(o.t >= "2022-04-01") & (o.t < "2026-08-31 23:59")]; r = np.random.default_rng(1818); J = []
    for y, n in N.items():
        g = o[o.t.dt.year == y].reset_index(drop=True); first = g.groupby("coin").t.min().dt.normalize(); w = g.tr.abs().to_numpy(); end = pd.Timestamp("2026-08-31") if y == 2026 else pd.Timestamp(f"{y}-12-31")
        for i in r.choice(len(g), n, p=w / w.sum()): q = g.loc[i]; a = first[q.coin]; d = a + pd.Timedelta(days=int(r.integers(0, (end - a).days + 1))); J.append((q.coin, str(q.t), str(d + pd.Timedelta(hours=q.t.hour)), "buy" if q.tr > 0 else "sell", round(float(abs(q.tr)), 5)))
    random.Random(1818).shuffle(J); return J
def cost(c, t, side):
    T = int(pd.Timestamp(t).timestamp()) * 1000 + 20000
    try: b, a = book.rebuild(book.events(c, T, 1), book.events(c, T, -1), T)
    except RuntimeError: return "not served"
    if not b or not a: return None
    m = (b[0][0] + a[0][0]) / 2; return [book.walk(L, z, m) for L in ((a, b) if side == "buy" else (b, a)) for z in (250, 2500)]      # own side 250, 2,500; the other side 250, 2,500
def fetch():
    had = sum(1 for _ in RAW.open()) if RAW.exists() else 0; J = plan()[had:]; print(had, "done,", len(J), "to do", flush=True); s = time.time()
    with ThreadPoolExecutor(16) as ex, RAW.open("a") as f:
        for i, (j, x) in enumerate(zip(J, ex.map(lambda j: (cost(j[0], j[1], j[3]), cost(j[0], j[2], j[3])), J))):
            f.write(json.dumps({"j": j, "bot": x[0], "random": x[1]}) + "\n"); f.flush()
            if i % 250 == 249: print(i + 1, round((time.time() - s) / 60, 1), "min", flush=True)
def read():
    R = [json.loads(l) for l in RAW.open()]; lost = [q["j"][1][:4] for q in R if "not served" in (q["bot"], q["random"])]; R = [q for q in R if "not served" not in (q["bot"], q["random"])]; T = pd.DataFrame([{"coin": q["j"][0], "t": q["j"][1], "u": q["j"][2], "side": q["j"][3], **{f"{n}{z}": (q[n][i] if q[n] else None) for n in ("bot", "random") for i, z in enumerate((250, 2500, "250o", "2500o"))}} for q in R]); T[[c for c in T if c[-1] in "0o"]] = T[[c for c in T if c[-1] in "0o"]].astype(float)
    T["year"] = T.t.str[:4].astype(int); T["hour"] = pd.to_datetime(T.t).dt.hour; T["d"], T["e"] = T.t.str[:10], T.u.str[:10]; C = pd.read_csv(book.HERE / "by_coin.csv", index_col=0); rng = np.random.default_rng(1)
    def ratio(g, z, fee=5):
        g = g.dropna(subset=[f"bot{z}", f"random{z}"]); a, b = g[f"bot{z}"], g[f"random{z}"]; v = lambda x, k: (x + fee).groupby(k).agg(["sum", "size"]).to_numpy(); A, B = v(a, g.d), v(b, g.e); m = lambda M, i: M[i, 0].sum() / M[i, 1].sum()
        s = [m(A, rng.integers(0, len(A), len(A))) / m(B, rng.integers(0, len(B), len(B))) for _ in range(1000)]; return len(g), float(a.mean() + fee), float(b.mean() + fee), float((a.mean() + fee) / (b.mean() + fee)), float(np.std(s))
    out = {}; say = lambda r: f"{r[3]:.2f} ± {r[4]:.2f}"
    for y, g in [*T.groupby("year"), ("2022-24", T[T.year < 2025]), ("2025-26", T[T.year > 2024])]:
        o = {"drawn and served": len(g), "pairs Kraken did not serve": sum(str(y) in (v, "2022-24" if v < "2025" else "2025-26") for v in lost), "no book, bot and random": [int(g.bot250.isna().sum()), int(g.random250.isna().sum())]}
        for z in (250, 2500): r = ratio(g, z); o |= {f"{z}: pairs": r[0], f"{z}: bot's moments, random, bps": [round(r[1], 1), round(r[2], 1)], f"{z}: RATIO": say(r), f"{z}: ratio, fee apart": say(ratio(g, z, 0))}
        if isinstance(y, (int, np.integer)): o["250: by_coin.csv for the same coins, bps"] = round(float(g.dropna(subset=["bot250"]).coin.map(pd.to_numeric(C[str(y)].astype(str).str.split(" ").str[0], errors="coerce")).mean()), 1)
        o |= {f"250: ratio, {n}": say(ratio(h, 250)) for n, h in (("midnight", g[g.hour == 0]), ("other hours", g[g.hour != 0]), ("purchases", g[g.side == "buy"]), ("sales", g[g.side == "sell"]))}; p = g.dropna(subset=["bot250", "bot250o", "bot2500", "bot2500o"]); o["2,500: own side less the other, bps"] = round(float((p.bot2500 - p.bot2500o).mean()), 2)
        o |= {"250: middle, 95 of 100, bot": [round(5 + float(v), 1) for v in g.bot250.quantile([.5, .95])], "random": [round(5 + float(v), 1) for v in g.random250.quantile([.5, .95])], "over 1.1": ratio(g, 250)[3] > 1.1}; out[str(y)] = o
    print(pd.DataFrame(out).to_string()); rows = []
    for (y, c), g in T.groupby(["year", "coin"]):
        for z in (250, 2500): n, a, b, r, e = ratio(g, z) if g[[f"bot{z}", f"random{z}"]].dropna().shape[0] > 1 else (0, np.nan, np.nan, np.nan, np.nan); rows.append({"year": y, "coin": c, "usd": z, "pairs": n, "bot": round(a, 1), "random": round(b, 1), "ratio": round(r, 2), "error": round(e, 2), "use the year's": n < 30})
    pd.DataFrame(rows).to_csv(book.HERE / "at_trades_by_coin.csv", index=False); (book.HERE / "at_trades.json").write_text(json.dumps(out, indent=0) + "\n")
if __name__ == "__main__": {"orders": orders, "fetch": fetch, "read": read}[sys.argv[1]]()
