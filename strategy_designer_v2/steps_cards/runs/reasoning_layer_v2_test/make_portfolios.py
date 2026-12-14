"""The test cases' portfolio files (runs/REASONING_LAYER_V2_TEST_RUN.md): only v8 has a sized file
(trading-bot/portfolios/v8_24coins/portfolio.json). For a version vN, the file is the live one with
`research_version` vN and its sizing measured again for vN's weights, the judge's frame (common/change.md, "the frame";
sizing.md: coin factors, correlation factor, size = accepted fall / (2 x worst fall at the factors), on the same 24
coins): `portfolio_book.Book.version_factors`. v8's own file is rebuilt the same way as a check (it must give the live
file's factors).

  VENV runs/reasoning_layer_v2_test/make_portfolios.py v8 v24 v14 v21 v6
"""
import copy, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import portfolio_book as pb  # noqa: E402

OUT = HERE / "portfolios"


def make(v):
    live = json.loads(pb.LIVE.read_text())
    p = copy.deepcopy(live)
    p["research_version"] = v
    tmp = OUT / f"{v}_24coins.json"
    OUT.mkdir(exist_ok=True)
    tmp.write_text(json.dumps(p, indent=1))
    B = pb.Book(538.0, tmp)
    f = B.version_factors()
    worst = f["worst_fall_at_the_factors"]
    p["coin_scaling"]["coin_scalar"] = {c + "USD": x for c, x in f["coin_factor"].items()} if not next(iter(f["coin_factor"])).endswith("USD") else dict(f["coin_factor"])
    p["coin_scaling"]["default_scalar"] = f["default_coin_factor"]
    p["coin_scaling"]["correlation_factor"] = f["correlation_factor"]
    p["size"] = round(pb.ACCEPTED / (2 * worst), 4)
    p["sizing_source"] = {"version": v, "how": "runs/reasoning_layer_v2_test/make_portfolios.py (Book.version_factors)",
                          "accepted_fall": pb.ACCEPTED, "worst_fall_at_the_factors": worst}
    p["strategies"] = [{"research": {"key": k}, "weight": round(w, 4)} for k, w in sorted(B.weights.items()) if w > 0]
    tmp.write_text(json.dumps(p, indent=1) + "\n")
    return {"version": v, "strategies": len(p["strategies"]), "size": p["size"], "worst": worst,
            "correlation_factor": f["correlation_factor"]}


if __name__ == "__main__":
    for v in sys.argv[1:]:
        print(make(v), flush=True)
