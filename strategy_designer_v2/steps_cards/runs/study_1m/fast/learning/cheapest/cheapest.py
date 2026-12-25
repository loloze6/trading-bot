"""The learning model's one bet, paid where it costs least. ONE variant, frozen (asked by the study session, 2026-12-24 22:58 Paris).   VENV_PYTHON cheapest.py past | later -> <same name>.json, .md
READ BEFORE, in another form: rise/trade.md, line "model | 5 coins": the average expected move, by its rank, held 4, 8, 24 hours, one hour late, each bet paid in full, 2022 to 2026: net -12, -4, +1, -4, -3 bps a dollar at 4 hours. checker_b/FINAL.md part 3: the common bet on ALL coins at 9.5 bps: Sharpe 0.75.
  Not read: the bet as the model holds it, 5 minutes late, on the 5 coins, to 2021, and beside the bot.
THE VARIANT: the candidate's sayings (trees, 4 hours, taught from the close; nothing taught again) and its trading rule give a position a coin, each hour; their AVERAGE over the coins open that hour (-1 to 1) is held, alike, on 5 coins, a fifth of the money each. No threshold of its own.
THE 5 COINS: rise/trade.py's rule, unchanged: largest median daily move of the year BEFORE over the cost in and out (that year's; 2022's, the first known, before 2023), 120 days at least. From 2022: the list rise/trade.json published. To 2021 the same rule, moves of the year before, COSTS OF 2022: known later only, said.
FILLED 5 minutes after the signal; an hour without that price: waits. COST: each coin's own (spread/by_coin.csv; to 2021 those of 2022; 9.5 bps beside). Changing coins at the new year is paid. Funding as in fast.py.
BESIDE, not variants: the model on all coins; its average position on all coins alike.
TO 2021 it goes on if, at the coins' own cost of 2022: t at least 2.9, and above 0 one hour late.   FROM 2022 NOT BLIND: read with this model four times (the reading, state, cost, dig 16).
MARK (theirs, before): on Kraken Futures' mark price, +0.2 of Sharpe beside the bot by size/mix.py's rule, AND 2025-26 above 0. Binance's 5th minute beside. A pass = for days to come only.
EXPECTED, the study session: cost a dollar down by a third or more, the gain a dollar too; about +0.0 beside the bot. MINE: cost a dollar down by 40 of 100, gain before costs down by 15 to 25; to 2021 Sharpe 1.5 to 2 at own costs (the coins' own part is lost); from 2022 0.3 to 0.6; beside the bot -0.1 to 0: the mark fails, 2024 again carries it.
Why this can't leak: positions from the hour's close and before, coins from the year before, fills 5 minutes after. The costs used to 2022 are the exception named above: they choose among coins, and are not a price."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "lasting"), str(HERE.parents[1] / "size")]
import numpy as np, pandas as pd
import lasting as L, walk as W, fast, signals as S
def chosen(C, years):
    c = L.own(list(C))["2022"] * 1e-4; d = C[C.index.hour == 0].pct_change(fill_method=None).abs(); o = {}
    for y in years: m = d.loc[str(y - 1)]; o[y] = list((m.median().where(m.notna().sum() >= 120) / (2 * c)).dropna().sort_values(ascending=False).index[:5])
    return o
def on(avg, few, cols):
    p = pd.DataFrame(0., avg.index, cols)
    for y, cs in few.items(): i = p.index.year == y; p.loc[i, cs] = np.repeat(avg[i].to_numpy()[:, None], len(cs), 1)
    return p
def bets(z, b, few): p = L.position(z, b, 4); live = (b["age"] >= 2160) & b["close"].notna(); a = p.where(live).mean(axis=1).fillna(0); cols = list(b["close"]); n = pd.Series({y: len(c) for y, c in few.items()}); N = pd.Series(n.reindex(p.index.year).to_numpy(), p.index); return {"VARIANT: the average on the 5 cheapest coins for their moves": (on(a, few, cols), N), "beside: the model on all coins": (p, None), "beside: the average on all coins alike": (pd.DataFrame(np.repeat(a.to_numpy()[:, None], len(cols), 1), p.index, cols).where(live, 0), None)}
if __name__ == "__main__":
    w = sys.argv[1]; R = {}; daily = {}; F = HERE / "past_daily.csv.gz"
    if w == "past":
        X, b = S.build(fast.COINS); z = pd.read_pickle(S.CACHE / "lasting_past_close_4.pkl"); P = L.price(list(b["close"]), b["close"].index).where(b["close"].notna()).where(b["age"] >= 2160)["2018-04-01":]; few = chosen(b["close"], range(2018, 2022)); cost = L.own(list(P)); at = {"Binance, 5th minute": P}; a = None
    else:
        assert json.loads((HERE / "past.json").read_text())["GOES ON"], "failed to 2021"; import mix
        X, b = S.build(fast.COINS, L.LAST, S.load(fast.COINS, L.LAST, L.HF)); z = pd.read_pickle(S.CACHE / "lasting_later_close_4.pkl"); few = {int(k): v for k, v in json.loads((HERE.parents[1] / "rise/trade.json").read_text())["few"].items()}; cost = L.own(fast.COINS); a = "2022-01-01"; old = pd.read_csv(F, index_col=0, parse_dates=True); ch = json.loads(mix.CH.read_text()); bot = mix.rd(mix.F / "bot_daily.csv.gz", stop="2026-08-31")
        at = {"Kraken's mark": pd.read_pickle(L.MARK), "Binance, 5th minute": L.price(list(b["close"]), b["close"].index).where(b["close"].notna()).where(b["age"] >= 2160)["2017":]}
    for k, pr in at.items():
        for n, (p, N) in bets(z, b, few).items():
            d, l = (L.days(p, pr, cost, a, i, N) for i in (0, 1)); r = L.line(d, l) | {"cost a dollar": round(1e4 * float(d.cost.sum() / d.traded.sum()), 1), "at 9.5 bps": fast.sh((f := L.days(p, pr, 9.5, a, 0, N)).net)}; daily[f"{n} | {k}" if a else n] = d.net if a else f.net
            if a:
                x = d.net; m = {q: mix.mix(SS, ch["BOT_PARTS"], ch["SWING"], ch["MOST"])[0][x.index[0]:"2026-08-31"] for q, SS in (("alone", {"bot": bot}), ("with", {"bot": bot, "learning": pd.concat([old[n].dropna(), x])}))}; r |= {"2025-26": fast.sh(x["2025":]), "link with the bot": round(float(x.corr(bot.reindex(x.index))), 2), "bot alone": fast.sh(m["alone"]), "with it": fast.sh(m["with"]), "with it, by year": {int(y): fast.sh(v) for y, v in m["with"].groupby(m["with"].index.year)}}; r["MARK"] = bool(n.startswith("VARIANT") and r["with it"] - r["bot alone"] >= .2 and r["2025-26"] > 0)
            R[f"{n} | {k}"] = r
    if not a: v = R["VARIANT: the average on the 5 cheapest coins for their moves | Binance, 5th minute"]; R["GOES ON"] = bool(v["t"] >= 2.9 and v["one hour late"] > 0)
    R["the 5 coins"] = few; (HERE / f"{w}.json").write_text(json.dumps(R, indent=1) + "\n"); pd.DataFrame(daily).to_csv(HERE / f"{w}_daily.csv.gz", float_format="%.6g"); q = [k for k in next(iter(R.values())) if k != "MARK"]; t = "| | " + " | ".join(q) + " |\n|" + "---|" * (len(q) + 1) + "\n" + "\n".join(f"| {k} | " + " | ".join(" ".join(map(str, v[c].values())) if isinstance(v[c], dict) else str(v[c]) for c in q) + " |" for k, v in R.items() if isinstance(v, dict) and "sharpe" in v) + f"\n\nThe 5 coins: {few}\n"; (HERE / f"{w}.md").write_text(t); print(t, {k: v for k, v in R.items() if k == "GOES ON"} or {k: v["MARK"] for k, v in R.items() if "MARK" in v})
