"""Check, not a variant: the 4-hour trees with other seeds (the draw of rows and signals), Binance closes. If the result moves a lot, it is luck. Nothing is chosen on it.   SEED=2 VENV_PYTHON seeds.py"""
import os, json, walk as W, signals as S, fast
X, b = S.build(fast.COINS); s, w, *_ = W.walk("trees", 4, X, b, b["close"]); j = fast.judge(W.rule((s * w * b["s"] * 2).where(b["age"] >= 2160)), fast.panel_from(b["close"].where(b["age"] >= 2160)["2018-04-01":], "1h"), "x", save=False, verbose=False)
o = {"seed": os.environ["SEED"], "sharpe": j["as decided"]["sharpe"], "t": j["as decided"]["t"], "one hour late": j["1 bar late"]["sharpe"], "by year": j["as decided"]["sharpe by year"]}; (W.RES / f"seed_{o['seed']}.json").write_text(json.dumps(o) + "\n"); print(o)
