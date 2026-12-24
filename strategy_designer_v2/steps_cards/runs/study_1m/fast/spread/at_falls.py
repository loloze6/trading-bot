"""What does a trade really cost when nearly all coins fall together, and is the gain of those moments still there once paid? Asked by the study session, 2026-12-24.   VENV_PYTHON at_falls.py fetch | read    -> at_falls.json, at_falls.md, at_falls_by_coin.csv
MOMENTS: falls/moments.csv, list "design", from 2022-04 (Kraken Futures' history starts there) to 2026-08. PURCHASE one hour after `known at`, plus 20 seconds; SALE 24 hours later, plus 20 seconds. COINS: the live coins of falls/ (never ICP, CVX, QNT, MANA); one is in when Kraken Futures has a book of it at the purchase and at the sale.
BOOKS: spread/book.py, 60 seconds each way, up to 2 pages of 1,000 events; cost with the first page alone beside it (in a rush one page covers a few seconds and misses orders: the cost is then too HIGH).
COST A SIDE: 5 bps + average price paid beyond the middle, 250 and 2,500 USD, own side only. ORDINARY: the same coin, the same hour, a day drawn in the same year (seed 2424), more than 2 days from any moment: average of its two sides.
AGITATED HALF: agitation over the middle one of ALL EARLIER moments of the list (falls/, B26).
NET GAIN A FALL, coins equal parts, from the books themselves: price got at the sale / price paid at the purchase - 1, less 2 x 5 bps and the day's funding; beside it the same between the two middles, and falls/'s own figure less 19 bps on the same moments. One vote a moment; error over moments.
MARK: an ordinary cost FLATTERS the result if the true cost of the way in and out is over 1.1 times the ordinary one, error counted. It MATTERS if it takes a tenth or more of the gain before costs, of all moments or of the agitated half.
THE CRASH HOUR (added after the first reading): the purchase of 2025-10-10 22:00 costs 13 % on average, the book is nearly empty (crash/ found the same): everything is shown with it and without it; the mark is read on both.
ORDER of work: moments shuffled (seed 2424): if Kraken's service is too slow, what is done by 15:45 UTC is a random draw, said so; 30 moments at least.
EXPECTED: the purchase 1.2 to 1.5 times the ordinary, the sale 1.1; 4 to 8 bps in all, against a gain of about 119 and 347: it flatters, it does not matter.
NOT SEEN: how far the price runs between the order's decision and its sending; 24 purchases at once by others doing the same. Can't leak: a cost and a gain already read; nothing is chosen."""
import json, sys, time; from concurrent.futures import ThreadPoolExecutor, as_completed; from pathlib import Path
import numpy as np, pandas as pd, book
FA = book.HERE.parent; sys.path[:0] = [str(FA), str(FA / "falls")]; RAW = Path("/root/spread/at_falls.jsonl"); H = pd.Timedelta("1h"); Z = (250, 2500)
def moments(): m = pd.read_csv(FA / "falls/moments.csv", parse_dates=["known at"]); m = m[m.list == "design"].sort_values("known at").reset_index(drop=True); m["cut"] = m.agitation.expanding().median().shift(1); m["hot"] = m.agitation > m.cut; return m
def plan():
    import moments as fm; P = fm.prices(); C = [c for c in P if c not in ("ICP", "CVX", "QNT", "MANA")]; A = moments()["known at"]; m = A[A >= "2022-04-01"]; m = m[m + 26 * H < pd.Timestamp("2026-08-31 23:00")]; r = np.random.default_rng(2424); J = []
    for t in m.sample(frac=1, random_state=2424):
        for c in C:
            if not np.isfinite(P.at[t, c]): continue
            days = pd.date_range(max(pd.Timestamp(f"{t.year}-01-01"), pd.Timestamp("2022-04-01"), P[c].first_valid_index().normalize()), min(pd.Timestamp(f"{t.year}-12-31"), pd.Timestamp("2026-08-30"))) + (t.hour + 1) % 24 * H; far = [d for d in days if (abs(A - d) > pd.Timedelta("48h")).all()]; J.append((c, str(t), str(t + H), str(t + 25 * H), str(far[int(r.integers(len(far)))])))
    return J
def look(c, t):
    T = int(pd.Timestamp(t).timestamp()) * 1000 + 20000
    try: f, w = book.events(c, T, 1, 2), book.events(c, T, -1, 2)
    except RuntimeError: return "not served"
    o = {}
    for n, k in (("one", 1000), ("two", 2000)):
        b, a = book.rebuild(f[:k], w[:k], T)
        if not b or not a: return None
        m = (b[0][0] + a[0][0]) / 2; o[n] = [m] + [book.walk(L, z, m) for L in (a, b) for z in Z]      # middle, buy 250, buy 2500, sell 250, sell 2500
    return o
def fetch():
    have = {(q["c"], q["t"]) for q in map(json.loads, RAW.open())} if RAW.exists() else set(); J = [j for j in plan() if (j[0], j[1]) not in have]; s = time.time(); print(len(have), "done,", len(J), "to do,", len({j[1] for j in J}), "moments", flush=True)
    def one(j):
        x = look(j[0], j[2]); return {"c": j[0], "t": j[1], "in": x, "out": look(j[0], j[3]) if isinstance(x, dict) else None, "ord": look(j[0], j[4]) if isinstance(x, dict) else None}
    with ThreadPoolExecutor(20) as ex, RAW.open("a") as f:
        for i in range(0, len(J), 240):
            for q in as_completed([ex.submit(one, j) for j in J[i:i + 240]]): f.write(json.dumps(q.result()) + "\n"); f.flush()
            print(min(i + 240, len(J)), round((time.time() - s) / 60, 1), "min", flush=True)
def read():
    M = moments().set_index("known at"); Af = pd.read_csv(FA / "falls/moments_after.csv", parse_dates=["known at"]); Af = Af[Af.list == "design"].set_index("known at")["after 24 h %"] * 100; import fast; F = fast.cs.funding(pd.date_range("2022-01-01", "2026-08-31"), sorted({json.loads(l)["c"] for l in RAW.open()})); R, lost, none = [], 0, 0
    for q in map(json.loads, RAW.open()):
        if "not served" in (q["in"], q["out"], q["ord"]): lost += 1; continue
        if not all(isinstance(q[k], dict) for k in ("in", "out", "ord")): none += 1; continue
        t = pd.Timestamp(q["t"]); fu = F[q["c"]].get((t + H).normalize(), np.nan); r = {"c": q["c"], "t": t, "middle": 1e4 * (q["out"]["two"][0] / q["in"]["two"][0] - 1), "funding": 1e4 * (fu if np.isfinite(fu) else .000237)}
        for n in ("one", "two"):
            for i, z in enumerate(Z): b, s, o1, o2 = q["in"][n][1 + i], q["out"][n][3 + i], q["ord"][n][1 + i], q["ord"][n][3 + i]; ok = None not in (b, s, o1, o2); r |= {f"in {z} {n}": 5 + b if ok else np.nan, f"out {z} {n}": 5 + s if ok else np.nan, f"ord {z} {n}": 5 + (o1 + o2) / 2 if ok else np.nan}
        R.append(r)
    T = pd.DataFrame(R); T["hot"] = T.t.map(M.hot); T["year"] = T.t.dt.year
    for z in Z: b, s = T[f"in {z} two"] - 5, T[f"out {z} two"] - 5; T[f"net {z}"] = 1e4 * ((1 + T.middle / 1e4) * (1 - s / 1e4) / (1 + b / 1e4) - 1) - 10 - T.funding
    rng = np.random.default_rng(1)
    def say(g):
        o = {"moments": g.t.nunique(), "coins a moment": round(len(g) / g.t.nunique(), 1)}; W = g.groupby("t").mean(numeric_only=True); ix = [rng.integers(0, len(W), len(W)) for _ in range(1000)]; f = lambda v: f"{v.mean():.0f} ({v.std() / len(v) ** .5:.0f})"
        for z in Z:
            i, u, d = (W[f"{k} {z} two"].to_numpy() for k in ("in", "out", "ord")); ra = lambda a, b: f"{np.nanmean(a) / np.nanmean(b):.2f} ± {np.std([np.nanmean(a[k]) / np.nanmean(b[k]) for k in ix]):.2f}"; o |= {f"{z}: purchase, sale, ordinary, bps a side": [round(float(np.nanmean(x)), 1) for x in (i, u, d)], f"{z}: purchase / ordinary": ra(i, d), f"{z}: sale / ordinary": ra(u, d), f"{z}: IN AND OUT / ORDINARY": ra(i + u, 2 * d), f"{z}: more than ordinary, in and out, bps": round(float(np.nanmean(i + u - 2 * d)), 1), f"{z}: NET GAIN A FALL, bps (error)": f(W[f"net {z}"].dropna())}
        o |= {"250: purchase / ordinary, one page": round(float(W["in 250 one"].mean() / W["ord 250 one"].mean()), 2), "gain between middles": f(W.middle), "falls/'s figure less 19 bps, same moments": f(Af.reindex(W.index).dropna() - 19), "250: dearest moment, in, bps": round(float(W["in 250 two"].max()), 1), "250: 95 of 100 purchases under": round(float(g["in 250 two"].quantile(.95)), 1)}; return o
    CR = T.t == pd.Timestamp("2025-10-10 21:00"); G = {"all": T, "all but the crash hour": T[~CR], "agitated, but it": T[T.hot & ~CR], "agitated half": T[T.hot], "the other half": T[~T.hot.astype(bool)], **{str(y): g for y, g in T.groupby("year")}}; O = {k: say(g) for k, g in G.items()}; X = pd.DataFrame(O); print("cells", len(T), "| pairs not served", lost, "| no book", none); print(X.to_string())
    T = T[~CR]; t = T.groupby("c")[["in 250 two", "out 250 two", "ord 250 two", "in 2500 two", "ord 2500 two"]].mean().round(1); t["in, agitated half"] = T[T.hot].groupby("c")["in 250 two"].mean().round(1); t["95 of 100 purchases under"] = T.groupby("c")["in 250 two"].quantile(.95).round(1); t["purchase / ordinary, agitated"] = (T[T.hot].groupby("c")["in 250 two"].mean() / T[T.hot].groupby("c")["ord 250 two"].mean()).round(2); t["moments"] = T.groupby("c").size(); t.sort_values("ord 250 two").to_csv(book.HERE / "at_falls_by_coin.csv"); (book.HERE / "at_falls.json").write_text(json.dumps(O | {"cells": len(T), "not served": lost, "no book": none}, indent=0) + "\n"); (book.HERE / "at_falls.md").write_text("| | " + " | ".join(X.columns) + " |\n|" + "---|" * (X.shape[1] + 1) + "\n" + "\n".join(f"| {k} | " + " | ".join(str(v) for v in w) + " |" for k, w in zip(X.index, X.to_numpy())) + "\n")
if __name__ == "__main__": {"fetch": fetch, "read": read}[sys.argv[1]]()
