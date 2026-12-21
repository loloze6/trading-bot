"""Live v8's points a year by strategy, at the live file's own size and weights, on its records (2016 to 2026-08-31,
after measured costs). Reads only. From steps_cards: VENV_PYTHON runs/why_v8_stopped_earning/v8_by_strategy.py"""
import sys
from pathlib import Path
import pandas as pd
C = Path(__file__).resolve().parents[2]
for p in ("orchestration/combine/helper", "common"):
    sys.path.insert(0, str(C / p))
import portfolio_book as pb  # noqa: E402

B = pb.Book(538.0, pb.LIVE)
out = {}
for k, w in B.weights.items():
    x = 100 * B.daily({k: w})
    out[pb.short(k)] = {"2016-21": x[:"2021"].sum() / 6, "2022": x["2022":"2022"].sum(),
                        "2023-24": x["2023":"2024"].sum() / 2, "2025-Aug26": x["2025":].sum() / (608 / 365)}
t = pd.DataFrame(out).T.sort_values("2023-24", ascending=False)
top = t.head(3)
print(t.round(1).to_string()); print("top 3", top.sum().round(1).to_dict()); print("12 others", t.iloc[3:].sum().round(1).to_dict())
