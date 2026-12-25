"""Are the author's coin-days whole? A strategy that trades on nearly every coin in a 4-month window and has NO row at all on a coin there was not run on it (rows with the three figures at 0 are left out of the files, so a quiet strategy proves nothing).
  CACHE=DIR TWO=DIR_of_later_two VENV_PYTHON -W ignore two_holes.py    -> two_holes.json
HOLE: no row, where the same strategy has 8 rows or more a coin and window elsewhere (its middle over the coin-windows it has). On the bot's coins the proof is my own run: turnover of the hole there. Asked of coins with a price that window (any strategy has a row).
Written before 2022-24 and the alike coins were looked at (the holes of 2025-26 on the bot's coins were seen first). Why this can't leak: it counts rows."""
import glob, hashlib, json, os; from pathlib import Path
import pandas as pd
W2 = Path(os.environ["TWO"]); C = Path(os.environ["CACHE"]); nm = lambda k: hashlib.md5(k.encode()).hexdigest()[:12]; WT = {}; BAR = {}; O = {}
for v in ("v8", "v28"):
    p = json.loads((W2 / f"pf_{v}.json").read_text())["strategies"]; t = sum(s["weight"] for s in p); WT[v] = {nm(s["research"]["key"]): 100 * s["weight"] / t for s in p}; BAR.update({nm(s["research"]["key"]): s["bar"] for s in p})
rd = lambda f: pd.read_csv(f, parse_dates=["day"]); win = lambda d: d.dt.year.astype(str) + "-" + ((d.dt.month - 1) // 4 + 1).astype(str)
own = pd.concat([pd.read_pickle(f).assign(strategy=f.name[:12]) for f in (C / "two").glob("*.days.pkl")]); own["day"] = pd.to_datetime(own.day); own = own[own.day >= "2025-01-01"]; own["coin"] = own.coin.str.removesuffix("USD").replace("SHIB", "1000SHIB"); own["w"] = win(own.day); OT = own.groupby(["strategy", "coin", "w"]).turn.sum()
for n, d in (("bot", rd(W2 / "tables/by_strategy_bot.csv.gz")), ("alike", pd.concat([rd(f) for f in sorted(glob.glob(str(W2 / "tables/by_strategy_alike_*.csv.gz")))]))):
    d["w"] = win(d.day); has = set(zip(d.coin, d.w)); r = d.groupby(["strategy", "coin", "w"]).size(); H = []
    for s, z in r.groupby("strategy"):
        if z.median() < 8: continue
        k = {(c, w) for _, c, w in z.index}; H += [(s, c, w) for c, w in has - k]
    H = pd.DataFrame(H, columns=["strategy", "coin", "w"]); tot = {w: sum(1 for c, x in has if x == w) for w in sorted({x for _, x in has})}
    t = H.groupby(["strategy", "w"]).size().unstack(fill_value=0); t = t[(t.max(axis=1) >= 6)]
    O[n] = {"coins there by window": tot, "strategies judged (8 rows or more)": int((r.groupby("strategy").median() >= 8).sum()), "holes by window": H.groupby("w").size().to_dict(), "strategies with 6 coins or more missing in a window": {f"{s} {BAR[s]} weight v8, v28 " + ", ".join(str(round(WT[v].get(s, 0), 1)) for v in WT): {w: int(x) for w, x in row.items() if x} for s, row in t.iterrows()}}
    if n == "bot": h = H[H.w >= "2025"]; q = OT.reindex(pd.MultiIndex.from_frame(h[["strategy", "coin", "w"]])).fillna(0).to_numpy(); O[n]["holes of 2025-26: how many, how many my run trades in"] = [len(h), int((q > 0).sum())]
    x = d.groupby(["strategy", d.day.dt.year]).turn.sum()
    if n == "bot": m = own.groupby(["strategy", own.day.dt.year]).turn.sum(); O[n]["turnover 2025, 2026 theirs of mine (under 0.8 only)"] = {f"{s} {BAR[s]}": [round(float(x.get((s, y), 0) / m[s, y]), 2) for y in (2025, 2026)] for s in BAR if min(float(x.get((s, y), 0) / m[s, y]) for y in (2025, 2026)) < .8}
Path(__file__).with_name("two_holes.json").write_text(json.dumps(O, indent=1) + "\n")
for n, z in O.items():
    for k, x in z.items(): print(n, "|", k, "|", x if not isinstance(x, dict) or len(x) > 20 or not any(isinstance(y, dict) for y in x.values()) else "\n   " + "\n   ".join(f"{a}: {b}" for a, b in x.items()))
