"""The bot's replay coin by coin, 2022-01-01 to 2026-08-31, on the prices it trades (joined): for size/mix_beside.py ONLY (the room shared, which decides nothing). No direction chooses anything on it.
  STUDY_CACHE=DIR VENV_PYTHON bot_positions_late.py -> bot_positions_from_2022.csv.gz : same columns as bot_positions_to_2021.csv.gz (bot_positions.py)"""
from pathlib import Path
import numpy as np, pandas as pd, fast, traded as T
if __name__ == "__main__":
    x = T.parts()["joined"].reset_index(); x.columns = ["day", "coin", "bar", "r", "held", "traded"]; x["coin"] = x.coin.str.removesuffix("USD"); x["gross"] = x.r + x.traded * x.coin.map({c: T.bt.engine_cost(c) for c in x.coin.unique()}); assert x.day.min() >= pd.Timestamp(fast.FIRST) and x.day.max() <= pd.Timestamp(fast.END)
    F = fast.cs.funding(pd.date_range(x.day.min(), x.day.max()), sorted(x.coin.unique())).stack(); f = F.reindex(pd.MultiIndex.from_arrays([x.day, x.coin])).to_numpy(); net = (x.gross - x.traded * 9.5e-4 * .82 - x.held * np.where(np.isnan(f), .000237, f)).groupby([x.day, x.coin]).sum().groupby(level=0).mean()
    ref = pd.read_csv(Path(__file__).with_name("bot_daily.csv.gz"), index_col=0, parse_dates=True).iloc[:, 0]["2022":]; g = (net - ref).abs().max(); assert g < 1e-6, g
    x[["day", "coin", "bar", "held", "gross", "traded"]].to_csv(Path(__file__).with_name("bot_positions_from_2022.csv.gz"), index=False, float_format="%.6g"); print(len(x), x.day.min(), x.day.max(), "largest gap to bot_daily", g)
