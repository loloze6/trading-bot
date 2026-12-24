"""Does a coin's death, its entry and its exit reach the account? The arithmetic of bot_moving.judge's book() on a made-up account; no real price.   /root/venv/bin/python moving/test_judge.py
Two coins, equal shares. X is held at 1 and falls 60 % on day 3, its last; it leaves the list on day 4 and is sold. Y is flat and never traded, on the list all along."""
import numpy as np, pandas as pd
days = pd.date_range("2022-01-01", periods=5); i = pd.MultiIndex.from_product([days, ["X", "Y"]]); x = pd.DataFrame(0., i, ["g", "prev_pos", "turn"]); x.loc[(days[0], "X"), "turn"] = 1; x.loc[(days[1], "X"), "prev_pos"] = 1; x.loc[(days[2], "X"), ["g", "prev_pos"]] = [-.6, 1]; x.loc[(days[3], "X"), "prev_pos"] = 1
M = pd.DataFrame(True, days, ["X", "Y"]); M.loc[days[3]:, "X"] = False; at = lambda m: m.stack().reindex(i).fillna(False).to_numpy(bool); now, was = at(M), at(M.shift(1, fill_value=False)); bps = .001
t = x.turn * now + x.prev_pos.abs() * (now != was); net = x.g * now - t * bps; n = pd.Series(now, i).groupby(level=0).sum(); d = net.groupby(level=0).sum() / n
want = [-.001 / 2, 0, -.6 / 2, -.001 / 1, 0]; assert np.allclose(d, want), d.tolist(); print("bought, held, the fall counted, sold when it leaves: ok", d.round(5).tolist())
