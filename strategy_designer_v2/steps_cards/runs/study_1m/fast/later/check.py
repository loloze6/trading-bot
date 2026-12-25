"""The main facts a second way: Binance SPOT closes and spot money instead of perpetuals, lists of 30, 60, 100, own code.   VENV_PYTHON -W ignore later/check.py   -> later/tables/check.json
Why this can't leak: each 1 January's list uses the 90 days before; the rest describes years that are over. A pair stopped keeps its last close."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); import exchanges as EX; x = EX.read("spot"); C, V = x["close"], x["value"]; out = {}; days = [str(d)[:10] for d in C.index]; c = C.to_numpy(float); v = np.nan_to_num(V.to_numpy(float)); names = list(C.columns); b = names.index("BTCUSDT"); drop = {"PAXGUSDT", "XAUTUSDT", "EURUSDT", "GBPUSDT", "AUDUSDT"}
for y, end in ((2022, "2022-12-31"), (2023, "2023-12-31"), (2024, "2024-12-31"), (2025, "2025-12-31"), (2026, "2026-08-31")):
    s, e = days.index(f"{y}-01-01"), days.index(end); m = v[s - 90:s].sum(0); ok = [i for i in range(len(names)) if np.isfinite(c[s - 90, i]) and np.isfinite(c[s - 1, i]) and i != b and names[i] not in drop]; ok.sort(key=lambda i: -m[i]); B = c[e, b] / c[s - 1, b] - 1
    for n in (30, 60, 100):
        g = []
        for i in ok[:n]: z = c[s:e + 1, i]; z = z[np.isfinite(z)]; g.append(z[-1] / c[s - 1, i] - 1)
        g = np.array(g); out[f"{y}, {n} coins"] = {"BTC %": round(100 * B), "middle %": round(100 * float(np.median(g))), "average %": round(100 * float(g.mean())), "above BTC, of 100": round(100 * float((g > B).mean())), "doubled": int((g > 1).sum())}
    out[f"ZEC, {y} %"] = round(100 * float(c[e, names.index("ZECUSDT")] / c[s - 1, names.index("ZECUSDT")] - 1))
for k, w in out.items(): print(k, w)
Path(__file__).with_name("tables").joinpath("check.json").write_text(json.dumps(out, indent=1) + "\n")
