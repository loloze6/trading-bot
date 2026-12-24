"""The proof of the rebuild on what is fetched so far: no cost is computed or shown.   VENV_PYTHON queue/proof_only.py"""
import gzip, pickle, sys; from multiprocessing import Pool; import numpy as np, pandas as pd, replay as R
def p(f): O, v = R.one(f); return v | {"orders": len(O)}
if __name__ == "__main__":
    with Pool(2) as q: V = pd.DataFrame(q.map(p, sorted(R.D.glob("*.pkl.gz"))))
    V["of 100"] = (100 * V["at the best price"] / V["trades checked"]).round(1); print(len(V), "coin-hours; trades at the best price, of 100:", round(100 * V["at the best price"].sum() / V["trades checked"].sum(), 1), "| ghosts", V.ghosts.sum(), "| no order behind", V["not of the market"].sum(), "| would be thrown away", int((~((V["at the best price"] >= .95 * V["trades checked"]) & (V.ghosts <= .92))).sum())); print(V[(V["of 100"] < 97) | (V.ghosts > 0) | (V.orders != 12) | (V["not of the market"] > 0)][["hour", "coin", "trades checked", "of 100", "ghosts", "not of the market", "orders"]].to_string())
