"""Stage 6's build proof (live_preparation/06_live.md, "The build"): a fixed paper run and a fixed live run (fake Kraken, simulated clock), written to OUT: the before/after proof."""
import importlib.util, json, sys
from pathlib import Path
BOT = Path("/home/user/trading-bot/trading-bot")
sys.path.insert(0, str(BOT))
import os; os.chdir(BOT)
spec = importlib.util.spec_from_file_location("t", BOT / "tests" / "test_live_portfolio.py")
t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
from live import kraken
from live.portfolio_paper import PaperRun
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
# paper, 10 days
clock = t.Clock("2025-05-20 14:20:07")
run = PaperRun(t._three_strategies(out / "a"), "paper", t.ClockedKraken(clock),
               lambda: {"total": 10_000.0, "positions": {"BTCUSD": 0.0, "ETHUSD": 0.0}},
               {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep, root=out / "runs")
run.run(max_cycles=24 * 10)
# live, 5 days, one refusal and one partial fill
calls = {"n": 0}
def policy(coin, hour):
    calls["n"] += 1
    if calls["n"] == 1: raise RuntimeError("insufficient margin")
    return 0.5 if calls["n"] == 2 else 1.0
clock = t.Clock("2025-05-20 14:20:07")
ex = t.TradingKraken(clock, policy)
p = t._three_strategies(out / "b")
run = PaperRun(p, "live", ex, ex.account, {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep,
               root=out / "runs", send=lambda coin, qty: kraken.send_market_order(ex, coin, qty))
run.run(max_cycles=24 * 5)
print("done", ex.positions)
