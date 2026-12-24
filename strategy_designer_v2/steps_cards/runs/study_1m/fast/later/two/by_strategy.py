"""One file by strategy for the checker: days as the engine gave them, no weight.   VENV_PYTHON -W ignore later/two/by_strategy.py   -> tables/by_strategy_bot.csv.gz (the bot's 24 coins), by_strategy_alike_<2022..2026>.csv.gz, strategies.csv
prev_pos = position at the previous day's close; turn = all changes of position in the day; ret = the day's return after the engine's own cost (add turn x engine_cost of the coin to undo it). Days with the three at 0 are left out.
Why this can't leak: copies finished days up to 2026-08-31 (asserted); chooses nothing."""
import hashlib, json, os, sys; from pathlib import Path; import pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; T = H / "tables"; O = Path("/root/two"); C = Path("/root/choice"); sys.path[:0] = [str(H), str(H.parent / "held"), str(H.parent / "choice"), str(FA), str(FA.parent)]
import importlib.util as iu, replay_days as rd; sp = iu.spec_from_file_location("two_match", H / "match.py"); TM = iu.module_from_spec(sp); sp.loader.exec_module(TM); SC = {p: d["size"] * d["coin_scaling"]["default_scalar"] for p, d in TM.PF.items()}
todo = json.loads((O / "todo.json").read_text()); M = json.loads((T / "match.json").read_text())["match"]; BOT = {c for m in M.values() for c in m}; left = {l["k"] for l in json.loads((T / "judge.json").read_text())["left out"]}; R, S = [], []
for s in todo:
    n = hashlib.md5(s["k"].encode()).hexdigest()[:12]; S.append({"strategy": n, "bar": s["bar"], "in the file": int(s["k"] not in left), **{f"{p} weight": s["weight"].get(p, 0) for p in SC}, **{f"{p} weight x size x default_scalar": s["weight"].get(p, 0) * SC[p] for p in SC}, "name": s["k"]})
    if s["k"] in left: continue
    D = [pd.read_csv(f) for per, old in (("22", "/root/moving"), ("25", "/root/more")) for f in (Path(old, "days", n + ".csv.gz"), C / per / "days_match" / (n + ".csv.gz"), C / per / "days_rest" / (n + ".csv.gz"), C / (per + "L") / "days_long" / (n + ".csv.gz"), O / "days" / f"{n}.{per}.main.csv.gz") if f.exists()]
    d = pd.concat(D).fillna({"ret": 0, "prev_pos": 0, "turn": 0}).drop_duplicates(["coin", "day", "window"]); d["day"] = d.day.astype(str).str[:10]; d["coin"] = d.coin.astype(str).str.removesuffix("USD"); d = d[(d.day >= "2022-01-01") & (d.day <= "2026-08-31")]; assert not d.duplicated(["coin", "day"]).any(); d.insert(0, "strategy", n); R.append(d.loc[(d[["ret", "prev_pos", "turn"]] != 0).any(axis=1), ["strategy", "day", "coin", "ret", "prev_pos", "turn"]])
R = pd.concat(R).sort_values(["strategy", "coin", "day"]); assert R.day.max() <= "2026-08-31"; cost = {c: rd.bt.engine_cost(c) for c in sorted(R.coin.unique())}
assert set(R.coin) >= BOT; R[R.coin.isin(BOT)].to_csv(T / "by_strategy_bot.csv.gz", index=False)
quarters = {(q, a) for q, m in M.items() for al in m.values() for a in al}; a = R[~R.coin.isin(BOT)]; q = pd.to_datetime(a.day).dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d"); a = a[[i in quarters for i in zip(q, a.coin)]]
for y, z in a.groupby(a.day.str[:4]): z.to_csv(T / f"by_strategy_alike_{y}.csv.gz", index=False)
pd.DataFrame(S).to_csv(T / "strategies.csv", index=False); (T / "engine_cost.json").write_text(json.dumps(cost) + "\n"); print(len(R), "rows;", R.strategy.nunique(), "strategies;", int(R.coin.isin(BOT).sum()), "on the bot's;", len(a), "alike; engine costs", sorted(set(cost.values())))
