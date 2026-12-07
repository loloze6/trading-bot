"""F4/F5: at a given account and size, which coins hold a typical position of at least K of Kraken's smallest orders.
A coin's position = size x account / N x (sum over strategies of weight x position), netted, as the bot nets them
(02_target_per_coin.md). Its typical size: the median of its absolute value on the days it is not flat, from v8's common
records (daily books at each day's bar, hourly and 4-hour books at each day's last bar). Smallest orders: live_history.json
(F4). The rule is applied until the list is stable (fewer coins, bigger slices). Prints the list.

  VENV_PYTHON coins_at_account.py ACCOUNT_USD SIZE [K]
"""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
account, size = float(sys.argv[1]), float(sys.argv[2])
K = float(sys.argv[3]) if len(sys.argv) > 3 else 4
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
parts = []
for b in v8["books"]:
    run, i = b["key"].split("__", 1)
    d = pd.read_csv(STEPS / "04_backtest" / run / "common/backtests" / i / "chart_bars.csv.gz",
                    usecols=["coin", "window", "timestamp", "position"])
    d["day"] = pd.to_datetime(d.timestamp).dt.normalize()
    d = d.groupby(["coin", "day"]).position.last().reset_index()
    parts.append(d.assign(wpos=d.position * b["weight"]))
net = pd.concat(parts).groupby(["coin", "day"]).wpos.sum()
active = net[net.abs() > 1e-9].abs()
typical_all = active.median()
typical = active.groupby(level="coin").median().to_dict()
orders = {r["coin"] + "USD": r["smallest_order_usd"] for r in json.loads((HERE.parent / "f4_coin_choice/live_history.json")
                                                                        .read_text())["coins"]}
eligible = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
            "LTC", "NEAR", "PEPE", "SUI", "TRX", "XMR", "XRP", "ZEC", "XLM", "SOL", "DASH", "UNI", "LINK", "SHIB"]
coins = [c + "USD" for c in eligible]
while True:
    n = len(coins)
    usd = {c: size * account / n * typical.get(c, typical_all) for c in coins}
    keep = [c for c in coins if usd[c] >= K * orders[c]]
    if keep == coins or not keep:
        break
    coins = keep
print(f"account {account:g} USD, size {size:g}, rule: typical position >= {K:g} smallest orders; "
      f"typical net share when active: {typical_all:.3f}")
print(f"{len(coins)} coins kept:")
for c in sorted(coins, key=lambda c: usd[c] / orders[c]):
    print(f"  {c:9s} typical {usd[c]:8.2f} USD, smallest order {orders[c]:7.4f} USD, {usd[c] / orders[c]:7.1f} orders")
