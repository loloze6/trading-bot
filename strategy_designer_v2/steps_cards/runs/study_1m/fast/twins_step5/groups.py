"""ONE BOOK, TWO ANSWERS FROM STEP 5: how often does "is it real" depend on the name's own test and not on the book? Asked by the study session, 2026-12-25; read only, no backtest.   VENV_PYTHON groups.py   -> groups.json, groups.csv
THE BOOKS: the register's 291 books with a common record (committed). SAME BOOK = on every coin and day both records have (25 coins of common_record_coins(), by name; 80 % of the smaller one at least; a record with holes is compared where it exists), the position at the day's last bar differs by less than 0.001 everywhere. NEAR = link of the positions 0.99 or more, not the same.
 Hourly and 4-hour books: a day's last position only says "maybe": then every bar's position is compared.
FOR EACH GROUP: step 5's answer and t under each name, twice: on the common record (information: 25 coins) and in its own run (the answer that counted, its own coins). Groups where the answers differ.
4: two names of one group both in v8, both in v28, or both held by v28's replay at one step (portfolio.json, honest.held.json.gz).
EXPECTED, written before: about 12 groups of 2 or 3 names, 28 names in all. The answer on the common record differs in 3 or 4 of the 12; in their own runs in 4 (other coins come in there). What differs is the test: the days ahead, a slope on the forecast against a plain average, and whether the coin's normal drift is taken out; rarely the cases. Their t lie within 1.5 of one another. The answer that differs is most often near the line of 2, so the line is as much the cause as the test.
 No two names of one book in v8 or v28 or at one step of the replay (I found none for two pairs this morning, whole/D_RUN.md); perhaps in v8, chosen before the pair rule.
Why this can't leak: finished records and answers compared; nothing chosen, no threshold moved."""
import gzip, json, sys; from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; sys.path[:0] = [str(S / "common")]; import coins
CO = [c + "USD" for c in coins.common_record_coins()]; REG = {b["key"]: b for b in json.loads((S / "orchestration/ideas_similarities_check/register/books.json").read_text())}
js = lambda p: json.loads(Path(p).read_text()) if Path(p).exists() else {}
rec = lambda b: S / "04_backtest" / b["run"] / "common/backtests" / b["id"] / "chart_bars.csv.gz"
def bars(b): d = pd.read_csv(rec(b), usecols=["coin", "timestamp", "position"]); d = d[d.coin.isin(CO)]; d["timestamp"] = d.timestamp.str.slice(0, 19); return d.drop_duplicates(["coin", "timestamp"], keep="last")
def ans(r): m = r.get("main_measure") or {}; st = m.get("statistic"); return r.get("status"), (st.get("value") if isinstance(st, dict) else st)
if __name__ == "__main__":
    K = [k for k, b in sorted(REG.items()) if rec(b).exists() and (S / "orchestration/common_record" / b["run"] / f"{b['id']}.json").exists()]; print(len(K), "books"); days = pd.date_range("2016-01-01", "2026-08-31"); P = np.full((len(K), len(CO) * len(days)), np.nan, "float32"); bar = {}
    for i, k in enumerate(K):
        d = bars(REG[k]); bar[k] = "1d" if d.timestamp.str.len().max() <= 10 else "short"; d["day"] = d.timestamp.str.slice(0, 10); d = d.groupby(["coin", "day"], as_index=False).last(); q = days.get_indexer(pd.to_datetime(d.day)); c = d.coin.map({x: j for j, x in enumerate(CO)}).to_numpy(); ok = q >= 0; P[i, c[ok] * len(days) + q[ok]] = d.position.to_numpy()[ok]
    has = ~np.isnan(P); n = has.sum(1); same, near = [], []; Z = np.nan_to_num(P)
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            b = has[i] & has[j]; m = int(b.sum())
            if m < .8 * min(n[i], n[j]): continue
            x, y = Z[i][b], Z[j][b]; g = float(np.abs(x - y).max())
            if g < 1e-3:
                if "short" in (bar[K[i]], bar[K[j]]):
                    q = bars(REG[K[i]]).merge(bars(REG[K[j]]), on=["coin", "timestamp"]); g = float((q.position_x - q.position_y).abs().max())
                if g < 1e-3: same.append((i, j)); continue
            if x.std() and y.std():
                r = float(np.corrcoef(x, y)[0, 1]); r >= .99 and near.append((K[i], K[j], round(r, 4), round(g, 3)))
    G = {i: i for i in range(len(K))}
    def top(i):
        while G[i] != i: i = G[i]
        return i
    for i, j in same: G[top(j)] = top(i)
    gr = {}; [gr.setdefault(top(i), []).append(K[i]) for i in range(len(K))]; gr = [v for v in gr.values() if len(v) > 1]; R = []
    B = {v: {b["key"] for b in js(S / f"orchestration/combine/portfolios/{v}/portfolio.json")["books"]} for v in ("v8", "v28")}; held = json.load(gzip.open(S / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; both = {}
    for g, v in enumerate(sorted(gr, key=lambda v: (-len(v), v[0]))):
        for k in v:
            b = REG[k]; o, t = ans(js(S / "05_verification" / b["run"] / "verdicts" / b["id"] / "result.json")); c = js(S / "05_verification" / b["run"] / "common/verdicts" / b["id"] / "result.json"); co, ct = ans(c); R.append({"group": g + 1, "key": k, "own answer": o, "own t": t, "common answer": co, "common t": ct, "common counts": json.dumps(c.get("counts")), "main measure": (c.get("main_measure") or {}).get("name"), "step 6 common": js(S / "06_profitability" / b["run"] / "common/checks" / b["id"] / "result.json").get("status"), "in": " ".join([p for p in B if k in B[p]] + (["replay"] if any(k in h for h in held.values()) else []))})
        both[g + 1] = {**{p: sorted(set(v) & B[p]) for p in B if len(set(v) & B[p]) > 1}, **{f"replay step {s}": sorted(set(v) & set(h)) for s, h in held.items() if len(set(v) & set(h)) > 1}}
    d = pd.DataFrame(R); d.to_csv(H / "groups.csv", index=False); diff = lambda c: [int(g) for g, x in d.groupby("group") if x[c].nunique(dropna=False) > 1]; o = {"books": len(K), "groups": len(gr), "names": len(d), "groups whose common answer differs": diff("common answer"), "groups whose own answer differs": diff("own answer"), "spread of t inside a group, common: middle, largest": [round(float(x), 2) for x in d.groupby("group")["common t"].agg(lambda v: v.astype(float).max() - v.astype(float).min()).quantile([.5, 1])], "two names at one date": {k: v for k, v in both.items() if v}, "near pairs (link 0.99 or more)": near}
    (H / "groups.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps({k: v for k, v in o.items() if k[:4] != "near"}, indent=0)); print("near pairs", len(near)); d["key"] = d.key.str.slice(0, 100); print(d.drop(columns=["common counts"]).to_string())
