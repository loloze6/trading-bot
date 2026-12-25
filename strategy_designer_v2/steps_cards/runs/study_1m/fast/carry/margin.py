"""Dig 20, part 1: can the bot's margin be the coins themselves? Kraken's public rules for clients of the European Economic Area, read 2026-12-25, in numbers.   VENV_PYTHON carry/margin.py   -> tables/margin.json, margin.csv
Account = 1 dollar. A part p is turned into BTC and ETH and the same amount of their perpetuals is sold; 1 - p stays in dollars; the bot trades on the same margin; the price is multiplied by x and nobody acts.
RULES (support.kraken.com): haircut of BTC and ETH 1 % (collateral-currencies-eea, 30 Oct 2026); margin asked 10 % to open, 5 % to keep (public list of instruments, retail, Europe); the coin held is NOT set against the perpetual sold: the pair asks its own margin
 (margin netting is for perpetual against dated contract only); a loss not covered by dollars bears 0.0025 % an hour, 21.9 % a year (fees page, 16 Nov 2026); a loss once taken is paid by turning coins into dollars at 0.2 %.
BOT, live size (live_preparation/06_live.md): positions 0.34 x the account on average, 2.18 at its worst, never over 3.
Why this can't leak: no price, no date: arithmetic on published rules."""
import json; from pathlib import Path; import pandas as pd
H, IM, MM, HOUR = .01, .10, .05, .000025; T = Path(__file__).resolve().parent / "tables"; T.mkdir(exist_ok=True)
def state(p, x, g, lost=0.):
    eq = p * x * (1 - H) - p * (x - 1) + (1 - p) - lost; debt = max(0., p * (x - 1) + lost - (1 - p)); keep = MM * (p * x + g)
    return {"coins, part of the account": p, "price x": x, "bot's positions": g, "bot has lost": lost, "margin value": round(eq, 3), "asked to keep all": round(keep, 3), "asked to open": round(IM * (p * x + g), 3), "free for new orders": round(eq - IM * (p * x + g), 3), "loss left before Kraken closes": round(eq - keep, 3), "debt in dollars": round(debt, 3), "its interest, % of the account a year": round(100 * debt * HOUR * 8760, 1)}
if __name__ == "__main__":
    R = pd.DataFrame([state(p, x, g, l) for g, l in ((.34, 0.), (2.18, .10)) for p in (0, .25, .5, .75, 1.) for x in (.5, .8, 1., 1.2, 2.)]); R.to_csv(T / "margin.csv", index=False); print(R.to_string(index=False))
    o = {f"largest part in coins without a debt, bot having lost {round(100 * l)} %": {f"price x {x}": round((1 - l) / x, 2) for x in (1.1, 1.2, 1.5, 2.)} for l in (0., .1, .2)}; (T / "margin.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
