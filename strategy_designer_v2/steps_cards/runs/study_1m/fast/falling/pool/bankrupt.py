"""Does any strategy of the bot come near an account at 0 or under? A list, asked by the study session.   VENV_PYTHON bankrupt.py   -> tables/bankrupt.json
Each coin has its own account in a record, 1,000 at the start of each 4-month window. LOWEST = its lowest value in a window, share of the start; WORST DAY = the largest loss from one day's last value to the next, share of the account. Both the strategy's own run record and its common record
(25 coins, what the replay reads); the 4 final coins are never read. Groups: 15 live (v8), 36 of v28, every strategy the replay held, and among them those held from 2022 on. Beside: the same strategies on the traded prices (joined/, day's returns only). NEAR 0 = lowest under 25 %."""
import gzip, json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1] / "fade"), str(HERE.parents[2])]; import data; STEPS = data.STEPS
def look(a):
    k, src, f = a
    if not f.exists(): return []
    b = pd.read_csv(f, usecols=["coin", "window", "timestamp", "position", "value"]); b = b[~b.coin.isin(["ICPUSD", "CVXUSD", "QNTUSD", "MANAUSD"])]; b["day"] = b.timestamp.astype(str).str[:10]; out = []
    for (c, w), g in b.groupby(["coin", "window"], sort=False): d = g.groupby("day").value.last(); r = d.pct_change(); i = g.value.idxmin(); out.append((k, src, c[:-3], w, round(float(g.value.min()) / 1000, 3), b.timestamp[i], round(float(r.min()), 3) if r.notna().any() else 0., r.idxmin() if r.notna().any() else "", round(float(g.position.abs().max()), 2)))
    return out
if __name__ == "__main__":
    import replay_days as rd
    R = rd.jr.ROWS; held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; G = {"15 live": set(data.bt.version_books("v8")[0]), "v28": set(data.bt.version_books("v28")[0]), "replay, held from 2022": {x for w, v in held.items() if int(w) >= 18 for x in v}, "replay, all": {x for v in held.values() for x in v}}; ks = sorted(set().union(*G.values())); rows = dict(R); rows.update({k: r for k, r in data.bt.version_books("v8")[1].items() if k in ks})
    J = [(k, s, STEPS / "04_backtest" / rows[k]["run"] / p / rows[k]["id"] / "chart_bars.csv.gz") for k in ks for s, p in (("own", "backtests"), ("common", "common/backtests"))]
    with ProcessPoolExecutor(4) as ex: X = pd.DataFrame([x for l in ex.map(look, J, chunksize=2) for x in l], columns=["key", "record", "coin", "window", "lowest", "lowest at", "worst day", "worst day at", "largest position"])
    bad = set(json.loads((HERE / "tables/bankrupt_16.json").read_text())) if (HERE / "tables/bankrupt_16.json").exists() else set(); out = {}
    if not bad:
        S = {f.parent.name: f for f in sorted(STEPS.glob("04_backtest/*/backtests/*/chart_bars.csv.gz"))}; I = pd.read_pickle(Path.home() / "fade_cache/ideas.pkl")
        for k, f in S.items():
            if k in I: b = pd.read_csv(f, usecols=["coin", "value"]); b = b[~b.coin.isin(["ICPUSD", "CVXUSD", "QNTUSD", "MANAUSD"])]; bad |= {f.parents[2].name + "__" + k} if (b.value <= 0).any() else set()
        (HERE / "tables/bankrupt_16.json").write_text(json.dumps(sorted(bad), indent=0) + "\n")
    print(len(bad), "records at 0 or under")
    for n, s in G.items():
        z = X[X.key.isin(s)]; out[n] = {"strategies": len(s), "with a bar file": int(z.key.nunique()), "among the 16": sorted(b for b in bad if b in s), "accounts (coin x window)": len(z), "at 0 or under": int((z.lowest <= 0).sum()), "under 25 %": int((z.lowest < .25).sum()), "under 50 %": int((z.lowest < .5).sum()), "five lowest": z.nsmallest(5, "lowest")[["key", "record", "coin", "lowest", "lowest at", "largest position"]].assign(key=lambda q: q.key.str[-48:]).to_numpy().tolist(), "five worst days": z.nsmallest(5, "worst day")[["key", "record", "coin", "worst day", "worst day at"]].assign(key=lambda q: q.key.str[-48:]).to_numpy().tolist()}; print(n, json.dumps(out[n], default=str, indent=1))
    c = X[X.key.isin(G["replay, held from 2022"])].groupby("coin").agg(lowest=("lowest", "min"), worst=("worst day", "min")); out["replay from 2022, by coin: lowest, worst day"] = c.T.to_dict("list"); out["coins"] = list(c.index); print(c.T.to_string())
    js = sorted((HERE.parents[2] / "joined").glob("*.csv.gz")); y = pd.concat([pd.read_csv(f).assign(f=f.name) for f in js]); out["traded prices, worst days of a coin's account"] = [len(js), *y.nsmallest(3, "ret")[["day", "coin", "ret"]].to_numpy().tolist()]; print(out["traded prices, worst days of a coin's account"]); (HERE / "tables/bankrupt.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
