"""Coin scaling's proof (03_coin_scaling.md): one backtest-mode run of a v8 folder on window w30, fixed inputs (the
research's price files, Kraken's steps as recorded on 2026-12-03, 10,000 USD), written under a given root, with the
code of a given checkout (master for the runs before the change, the working branch after).

    VENV_PYTHON live_preparation/coin_scaling_proof/coin_scaling_proof.py CHECKOUT ROOT NAME FOLDER VARIANT

CHECKOUT: the repository's root whose trading-bot/ code runs. FOLDER: v8_12coins or v8_20coins (read from this
checkout's portfolios/, the same on master). VARIANT: none (the folder as it is), off (a copy with the block of
v8_20coins_coinscaled and "on": false), on (a copy with that block on; for v8_20coins, the folder
v8_20coins_coinscaled itself).
Why this cannot leak: it runs the backtest mode unchanged; coin scaling only multiplies real money after decisions."""
import json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
OURS = HERE.parents[1] / "trading-bot"
checkout, root, name, folder, variant = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
sys.path.insert(0, str(checkout / "trading-bot"))
from live.portfolio_run import run_backtest_mode  # noqa: E402

src = OURS / "portfolios" / folder
block = json.loads((OURS / "portfolios" / "v8_20coins_coinscaled" / "portfolio.json").read_text())["coin_scaling"]
if variant == "on" and folder == "v8_20coins":
    src = OURS / "portfolios" / "v8_20coins_coinscaled"
elif variant in ("on", "off"):
    tmp = root / f"_folder_{name}"
    shutil.copytree(src, tmp)
    doc = json.loads((tmp / "portfolio.json").read_text())
    doc["coin_scaling"] = {**block, "on": variant == "on"}
    (tmp / "portfolio.json").write_text(json.dumps(doc, indent=1) + "\n")
    src = tmp
elif variant != "none":
    sys.exit(f"variant {variant!r}: none, off or on")
raw = json.loads((HERE.parent / "parameters" / "steps_2026-12-03.json").read_text())
steps = {f"{c}USD": v["step"] for c, v in raw.items()}
print(run_backtest_mode(str(src / "portfolio.json"), name, "own", "windows", "w30-w30", 10000.0, steps,
                        root=root, workers=4))
