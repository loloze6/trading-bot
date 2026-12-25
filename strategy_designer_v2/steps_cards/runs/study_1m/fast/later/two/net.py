"""Money traded a day after the strategies of a portfolio are netted against each other, and the levels on the bot's 24 coins at their own measured costs (RUN.md, "One net order a coin").   VENV_PYTHON -W ignore later/two/net.py [try]   -> tables/net_traded.csv.gz, net.json
Why this can't leak: finished coin-days up to 2026-08-31 (asserted); costs only; chooses nothing. The measured cost of a year is that year's own: a cost, not a signal."""
import hashlib, json, sys; from pathlib import Path; import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; FA = H.parents[1]; T = H / "tables"; O = Path("/root/two"); C = Path("/root/choice"); trial = "try" in sys.argv
todo = json.loads((O / "todo.json").read_text()); PF = json.loads((T / "match.json").read_text())["match"]; BOT = sorted({c for m in PF.values() for c in m}); assert len(BOT) == 24, len(BOT)
import importlib.util as iu; sys.path[:0] = [str(H), str(H.parent / "held"), str(H.parent / "choice"), str(FA), str(FA.parent)]; sp = iu.spec_from_file_location("two_match", H / "match.py"); TM = iu.module_from_spec(sp); sp.loader.exec_module(TM); SC = {p: d["size"] * d["coin_scaling"]["default_scalar"] for p, d in TM.PF.items()}
left = {l["k"] for l in json.loads((T / "judge.json").read_text())["left out"]}; P = {}
for s in todo:
    if s["k"] in left: continue
    n = hashlib.md5(s["k"].encode()).hexdigest()[:12]; D = [pd.read_csv(f, parse_dates=["day"]).fillna({"ret": 0, "prev_pos": 0, "turn": 0}) for per, old in (("22", "/root/moving"), ("25", "/root/more")) for f in (Path(old, "days", n + ".csv.gz"), C / per / "days_match" / (n + ".csv.gz"), C / per / "days_rest" / (n + ".csv.gz"), C / (per + "L") / "days_long" / (n + ".csv.gz"), O / "days" / f"{n}.{per}.main.csv.gz", O / "days" / f"{n}.{per}.mend.csv.gz") if f.exists()]
    d = pd.concat(D).drop_duplicates(["coin", "day", "window"]); d["coin"] = d.coin.astype(str).str.removesuffix("USD"); d = d[(d.day >= "2022-01-01") & (d.day <= "2026-08-31")].sort_values(["coin", "day"]); g = d.groupby("coin"); nx = g.prev_pos.shift(-1).where(g.day.shift(-1) == d.day + pd.Timedelta("1D"), 0.); d["move"] = nx - d.prev_pos; d["inside"] = (d.turn - d.move.abs()).clip(lower=0); sl = s["bar"] != "1d"
    for p in SC:
        if p in s["weight"]: w = s["weight"][p] * SC[p]; P.setdefault(p, []).append(pd.DataFrame({"day": d.day, "coin": d.coin, "alone": d.turn * w, "daily": 0. if sl else d.move * w, "hours": d.turn * w if sl else 0., "all": d.move * w, "inside": d.inside * w, "in_d": 0. if sl else d.inside * w}))
R = []
for p, x in P.items():
    x = pd.concat(x).groupby(["day", "coin"], as_index=False).sum(); x["most"] = x.daily.abs() + x.in_d + x.hours; x["least"] = x["all"].abs() + x.inside; x["most"] = x[["most", "alone"]].min(axis=1); x["least"] = x[["least", "most"]].min(axis=1)
    k = pd.read_csv(T / f"days_{p}.csv.gz", parse_dates=["day"]); y = k.merge(x[["day", "coin", "alone", "most", "least"]], on=["day", "coin"], how="left"); bad = y[(y.traded - y.alone).abs() > 2e-4]; len(bad) and print(p, len(bad), bad.head(8).to_string()); assert np.allclose(y.traded, y.alone, atol=2e-4), float((y.traded - y.alone).abs().max()); R.append(y.assign(p=p))
R = pd.concat(R); assert R.day.max() <= pd.Timestamp("2026-08-31")
m = pd.read_csv(FA / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(str(v).split("±")[0]) if isinstance(v, str) else np.nan).bfill(axis=1)
v = pd.read_csv(FA / "venues/by_coin.csv"); v = np.log(v[v.place.isin(["Hyperliquid", "OKX", "Kraken Futures", "Bitget", "Gate", "KuCoin"])].pivot(index="coin", columns="place", values="250").astype(float)); near = {}
v = v.rename(index={"SHIB": "1000SHIB"})
known = list(m.index)
for c in [c for c in BOT if c not in known]: near[c] = (v.loc[v.index.isin(known)] - v.loc[c]).abs().mean(axis=1).nsmallest(3).index.tolist(); m.loc[c] = m.loc[near[c]].mean()
b = R[R.coin.isin(BOT)].copy(); b["y"] = b.day.dt.year.astype(str); b["bps"] = [m.at[c, y] for c, y in zip(b.coin, b.y)]; out = {"the 5 coins not measured: mean of the 3 measured coins whose books look the most alike": near, "coins of the bot": BOT}

pl = {(q, c): t[1] for q, r in json.loads((T / "match.json").read_text())["table"].items() for c, t in r.items()}; qs = b.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d"); rate = np.array([(9.5 if k < 12 else 15 if k < 25 else 20 if k < 60 else 25) * {"2022": 1.6, "2023": 1.4}.get(y, 1.) * .82 for k, y in zip([pl[i] for i in zip(qs, b.coin)], b.y)]); b["before"] = b.net + b.traded * rate / 1e4
for nm, t, r in (("as charged so far", "alone", rate), ("own costs, nothing netted", "alone", b.bps), ("own costs, netted, most", "most", b.bps), ("own costs, netted, least", "least", b.bps)): b[nm] = b.before - b[t] * r / 1e4
cols = list(b.columns[-4:]); days = pd.date_range("2022-01-01", "2026-08-31")
for p, x in b.groupby("p"):
    bk = x.groupby("day")[["before", *cols]].mean().reindex(days).fillna(0); yy = bk.index.year.astype(str); per = {"2022-26": yy > "0", "2022-24": yy < "2025", "2025-26": yy > "2024", **{y: yy == y for y in ("2022", "2023", "2024", "2025", "2026")}}
    out[p] = {"euros a year on 1,000 given to each coin": {c: {k: round(365e3 * bk[c][i].mean(), 1) for k, i in per.items()} for c in bk}, "sharpe": {c: {k: round(float(bk[c][i].mean() / bk[c][i].std() * 365 ** .5), 2) for k, i in per.items()} for c in bk}, "traded a day, % of the coin's money": {t: round(100 * float(x[t].mean()), 2) for t in ("alone", "most", "least")}, "own cost paid, bps a side, weighted by what is traded": {y: round(float((z.bps * z.most).sum() / z.most.sum()), 1) for y, z in x.groupby("y")}}
if trial: print("trial, no gain shown;", near, {p: out[p]["traded a day, % of the coin's money"] for p in SC}, {p: out[p]["own cost paid, bps a side, weighted by what is traded"] for p in SC})
else: R[["p", "day", "coin", "alone", "most", "least"]].rename(columns={"p": "portfolio"}).assign(day=R.day.dt.strftime("%Y-%m-%d")).to_csv(T / "net_traded.csv.gz", index=False, float_format="%.4g"); (T / "net.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
