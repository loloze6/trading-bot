"""What the bot would need to run learning_trees_4h: measured, nothing built.   VENV_PYTHON live_needs.py -> tables/live_needs.json    (data to 2021-12-31; the times are of this container's cores, one used)
WRITTEN BEFORE: the hour's work (signals and sayings for all coins) should take under 5 seconds; signals made from the last 760 hours only must equal those made from the whole history."""
import json, time
import numpy as np, pandas as pd
import signals as S, walk as W, fast
p = S.load(fast.COINS); X, b = S.build(fast.COINS, p=p); names = list(X); out = {}; C = b["close"]
q = {k: v.iloc[-760:] for k, v in p.items()}; t = time.time(); Y, c = S.build(fast.COINS, p=q); out["signals of the hour, seconds"] = round(time.time() - t, 2); out["largest difference with the whole history's, last hour"] = max(float((Y[k].iloc[-1] - X[k].iloc[-1]).abs().max()) for k in names); out["usual move, largest relative difference"] = float((c["s"].iloc[-1] / b["s"].iloc[-1] - 1).abs().max())
A = np.stack([X[k].to_numpy() for k in names], -1); scale = (b["s"] * 2).to_numpy("float32"); L = np.log(C); y = (L.shift(-4) - L).to_numpy("float32") / scale; can = np.isfinite(scale) & (b["age"].to_numpy() >= 720) & C.notna().to_numpy() & np.isfinite(y); t = time.time(); m = W.model("trees").fit(A[can], np.minimum(np.abs(y[can]), 5)); z = np.maximum(m.predict(A[can]), .1); w = W.model("trees").fit(A[can], np.clip(y[can] / z, -4, 4)); out["rows taught"], out["teaching both models, seconds"] = int(can.sum()), round(time.time() - t)
B = np.stack([Y[k].to_numpy()[-1] for k in names], -1); t = time.time(); m.predict(B); w.predict(B); out["sayings of the hour, seconds"] = round(time.time() - t, 3); out["size of the two models, KB"] = [round(len(x.booster_.model_to_string()) / 1e3) for x in (m, w)]
(W.RES / "live_needs.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
