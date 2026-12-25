"""The bot's net position by coin and day (replay of finding 82, whole records) -> /root/prize/bot.pkl: day x coin, held during the day, known at the close before; and its trades. Uses pull/days_out.py's own lines."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; F = H.parent / "pull/days_out.py"; s = F.read_text().split("P = pd.read_pickle(O")[0]; tail = "P = pd.read_pickle(O" + F.read_text().split("P = pd.read_pickle(O")[1].split("wt = lambda")[0]; __file__ = str(F); exec(s); exec(tail)
W8 = {b["key"]: b["weight"] for b in json.loads((V.parent / "v8/portfolio.json").read_text())["books"]}
def one(parts, f):
    g = pd.concat([(lambda x: x[(x.index.get_level_values(0) >= a) & (x.index.get_level_values(0) <= z)] * v)(days(k)) for w_, a, z in parts for k, v in w_.items() if v]).groupby(level=[0, 1]).sum(); g.index = g.index.set_levels(g.index.levels[1].str.removesuffix("USD"), level=1); pd.to_pickle({"pos": g.prev_pos.unstack(), "turn": g.turn.unstack(), "ret": g.ret.unstack()}, f); print(f, g.prev_pos.unstack().shape)
one(R, "/root/prize/bot.pkl"); one([(W8, "2016-01-01", "2026-08-31")], "/root/prize/bot_v8.pkl")
