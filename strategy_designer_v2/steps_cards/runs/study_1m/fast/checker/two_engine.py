"""The 4h and 1h strategies of v8 and v28 rerun by the engine (joined_replay.one, unchanged) on the bot's 24 coins, windows 19 to 32 (2022-01 to 2026-08-31), to have positions bar by bar: netting needs the hour of every trade.
  PRICE_SERIES=joined STUDY_CACHE=CACHE CACHE=DIR PF=DIR_WITH_pf_v8.json VENV_PYTHON two_engine.py [1d]   -> CACHE/two/<name>.pkl, .days.pkl. Resumable; largest weight first.
Why this can't leak: finished plans on past windows; nothing is chosen from them; no price after 2026-08-31 is read by a window."""
import hashlib, json, os, shutil, sys, time; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import joined_replay as jo
from rebuild_traded import ROWS
O = Path(os.environ["CACHE"]) / "two"; O.mkdir(exist_ok=True); PF = {v: json.loads((Path(os.environ["PF"]) / f"pf_{v}.json").read_text()) for v in ("v8", "v28")}; COINS = [c[:-3] for c in PF["v28"]["coins"]]; WS = list(range(19, 33)); assert jo.W[31]["test"]["end"] <= "2026-08-31"
def go(j):
    n = jo.name(j[0]); f = O / f"{n}.pkl"
    if f.exists(): return n, "there"
    try:
        d, sec, bad = jo.one(j, COINS, "x"); x = pd.read_csv(jo.RAW / n / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]); d.to_pickle(O / f"{n}.days.pkl"); x.to_pickle(f); shutil.rmtree(jo.RAW / n); return n, j[2]["bar"], len(d), d.coin.nunique(), round(sec), bad[:3]
    except Exception as e: return n, "FAILED", type(e).__name__, str(e)[:300]
if __name__ == "__main__":
    w = {}
    for p in PF.values():
        for s in p["strategies"]: w[s["research"]["key"]] = w.get(s["research"]["key"], 0) + s["weight"] / sum(x["weight"] for x in p["strategies"])
    J = [(k, WS, ROWS[k]) for k in sorted(w, key=w.get, reverse=True) if (ROWS[k]["bar"] == "1d") == ("1d" in sys.argv)]; t = time.time(); print(len(J), "to run", flush=True)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(go, J): print(*r, round((time.time() - t) / 60, 1), "min", flush=True)
