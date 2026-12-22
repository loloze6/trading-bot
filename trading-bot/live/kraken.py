"""Kraken Futures for live runs: completed candles, the account's value and position; Kraken spot's hourly volume.

Business: live decisions must use the same kind of candles as the backtest, and the real book is read from the
exchange. Kraken Futures linear perpetuals only (`PF_...`, quoted and settled in USD, 1 contract = 1 coin): the book's
USD arithmetic fits them; the inverse ones (`PI_...`, settled in the coin) do not.

Why this can't leak: a candle is kept only once its whole period has passed on the clock given (`now`); the
candle Kraken is still forming is dropped.

Keys come from two environment variables and are never logged or written anywhere.
"""
from __future__ import annotations

import os
import time

import pandas as pd

KEY_VAR, SECRET_VAR = "KRAKEN_FUTURES_API_KEY", "KRAKEN_FUTURES_API_SECRET"
REAL_HOST = "futures.kraken.com"
TIMEFRAMES = {60: "1m", 300: "5m", 900: "15m", 1800: "30m", 3600: "1h", 14400: "4h", 43200: "12h", 86400: "1d"}
COLUMNS = ["timestamp", "open", "high", "low", "close", "volume"]
MIN_ORDER_VALUE = 0.01   # USD: Kraken Futures refuses an order worth less ("SMALL_ORDER_LIMIT_EXCEEDED: Notional size is
                         # lower than the small order threshold of 0.01 USD"; REST: tooManySmallOrders; 06_live.md)


def keys_present() -> bool:
    return bool(os.environ.get(KEY_VAR)) and bool(os.environ.get(SECRET_VAR))


def make_exchange(target: str = "real", test_host: str | None = None, with_keys: bool = True):
    """A ccxt Kraken Futures client. target 'real' = futures.kraken.com; 'test' = the host Kraken gives for its
    test environment (its public demo was decommissioned on 2026-07-14, so there is no default)."""
    import ccxt
    import truststore
    truststore.inject_into_ssl()   # this PC's HTTPS needs the Windows certificate store
    ex = ccxt.krakenfutures({"enableRateLimit": True})
    if target == "test":
        if not test_host:
            raise ValueError("target 'test' needs test_host: Kraken's public demo is retired; put the host Kraken "
                             "gave you in live_config.json")
        ex.urls["api"] = {k: v.replace(REAL_HOST, test_host) for k, v in ex.urls["api"].items()}
    elif target != "real":
        raise ValueError(f"target must be 'real' or 'test', not {target!r}")
    if with_keys and keys_present():
        ex.apiKey, ex.secret = os.environ[KEY_VAR], os.environ[SECRET_VAR]
    return ex


def make_spot():
    """A ccxt client of Kraken's spot market, public data only, no key: the joined series' volume (live/candles.py).
    Kraken limits a pair's public candles to about one call a second; a run asks each pair once an hour, twice at most."""
    import ccxt
    import truststore
    truststore.inject_into_ssl()
    return ccxt.kraken({"enableRateLimit": True, "rateLimit": 250, "timeout": 5000})


def fetch_spot_volume(spot, symbol: str, since: pd.Timestamp, now: pd.Timestamp) -> pd.Series:
    """Kraken spot's traded volume (in coins) of each hour starting at or after `since` and fully passed at `now`,
    indexed by the hour's start, naive UTC; an hour without a trade is given with 0. Kraken gives the last 720 hours at
    most, whatever `since` says."""
    since_ms, now_ms = _ms(since), _ms(now)
    rows = [r for r in spot.fetch_ohlcv(f"{symbol[:-3]}/USD", "1h", since=since_ms, limit=720)
            if r[0] >= since_ms and r[0] + 3_600_000 <= now_ms]
    return pd.Series([float(r[5]) for r in rows], index=pd.to_datetime([r[0] for r in rows], unit="ms"),
                     dtype=float).sort_index()


def ccxt_symbol(symbol: str) -> str:
    """The research's coin name (BTCUSD) -> ccxt's linear perpetual (BTC/USD:USD -> Kraken PF_XBTUSD)."""
    if not symbol.endswith("USD") or len(symbol) <= 3:
        raise ValueError(f"symbol must be <COIN>USD, e.g. BTCUSD, not {symbol!r}")
    return f"{symbol[:-3]}/USD:USD"


def instrument_id(ex, symbol: str) -> str:
    ex.load_markets()
    market = ex.markets.get(ccxt_symbol(symbol))
    if market is None or not market.get("linear"):
        raise ValueError(f"{symbol}: no linear perpetual on Kraken Futures")
    return market["id"]


def fetch_completed_candles(ex, symbol: str, interval_seconds: int, since: pd.Timestamp,
                            now: pd.Timestamp) -> pd.DataFrame:
    """Candles of `interval_seconds` starting at or after `since` whose period has fully passed at `now`.
    Timestamps are the candle's start, naive UTC (the backtest's convention). Pages through Kraken's 2000-row limit."""
    tf = TIMEFRAMES.get(interval_seconds)
    if tf is None:
        raise ValueError(f"no Kraken candle size of {interval_seconds} s; one of {sorted(TIMEFRAMES)}")
    step_ms = interval_seconds * 1000
    since_ms, now_ms = _ms(since), _ms(now)
    rows, cursor = [], since_ms
    while cursor + step_ms <= now_ms:
        page = ex.fetch_ohlcv(ccxt_symbol(symbol), tf, since=cursor, limit=2000)
        page = [r for r in page if r[0] >= cursor]
        if not page:
            break
        rows += page
        cursor = page[-1][0] + step_ms
    df = pd.DataFrame(rows, columns=COLUMNS).drop_duplicates("timestamp")
    df = df[(df["timestamp"] >= since_ms) & (df["timestamp"] + step_ms <= now_ms)]
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    return df.sort_values("timestamp").reset_index(drop=True)


def account(ex, coins) -> dict:
    """The real account, read only: its total in USD (Kraken's 'portfolioValue' of the multi-collateral account:
    collateral plus open profit or loss and funding, as account_snapshot reads it) and the signed position in coins
    on each linear perpetual: every one of `coins` (0 when none) and any other the account holds, under its research
    name (BTCUSD), so the bot sees a coin left out of its portfolio (live_preparation/06_live.md, cases 1 to 3). Two
    requests, whatever the number of coins."""
    total = float(ex.privateGetAccounts()["accounts"]["flex"]["portfolioValue"])
    ex.load_markets()
    ids = {m["id"].lower(): f"{m['base']}USD" for m in ex.markets.values() if m.get("linear") and m.get("swap")}
    ids.update({instrument_id(ex, c).lower(): c for c in coins})
    positions = {c: 0.0 for c in coins}
    for p in ex.privateGetOpenpositions().get("openPositions", []):
        c = ids.get(str(p.get("symbol", "")).lower())
        if c is not None:
            size = float(p["size"])
            positions[c] = positions.get(c, 0.0) + (size if p.get("side") == "long" else -size)
    return {"total": total, "positions": positions}


def instrument_steps(coins, ex=None) -> dict:
    """Each coin's step on Kraken Futures: the smallest quantity its linear perpetual accepts (public instruments
    list, ccxt `precision.amount`), e.g. BTCUSD 0.0001, ZECUSD 0.01."""
    ex = ex or make_exchange("real", with_keys=False)
    ex.load_markets()
    steps = {}
    for c in coins:
        market = ex.markets.get(ccxt_symbol(c))
        if market is None or not market.get("linear"):
            raise ValueError(f"{c}: no linear perpetual on Kraken Futures")
        steps[c] = float(market["precision"]["amount"])
    return steps


def send_market_order(ex, coin: str, qty: float) -> dict:
    """`live` (03_live_mode.md): one market order on the coin's linear perpetual, `qty` coins (+ buy, - sell); returns
    what Kraken reports: the quantity filled, its average price, the fee, the order's id. A refusal raises (the
    caller records it). Kraken fills a market order at once; what it reports is recorded as given."""
    order = ex.create_order(ccxt_symbol(coin), "market", "buy" if qty > 0 else "sell", abs(qty))
    fee = order.get("fee") or {}
    return {"filled": order.get("filled"), "price": order.get("average") or order.get("price"),
            "fee": fee.get("cost") if isinstance(fee, dict) else fee, "order_id": order.get("id"), "error": ""}


def check(symbol="BTCUSD"):
    """Read-only (`python main.py live_check`): Kraken Futures reachable, the coin's perpetual, the last completed
    hourly candles, and with a key in the environment the account's total and the coin's position."""
    ex = make_exchange("real")
    print(f"instrument: {symbol} -> {instrument_id(ex, symbol)}")
    now = utc_now()
    rows = fetch_completed_candles(ex, symbol, 3600, now - pd.Timedelta(hours=4), now)
    print(f"now (UTC): {now}\nlast complete hourly candles:\n{rows.to_string(index=False)}")
    print(f"key found: {'yes' if keys_present() else 'no'}")
    if keys_present():
        snap = account(ex, [symbol])
        print(f"account total (USD): {snap['total']:.2f}; position {symbol}: {snap['positions'][symbol]}")


def _ms(ts) -> int:
    ts = pd.Timestamp(ts)
    if ts.tzinfo is not None:
        ts = ts.tz_convert("UTC").tz_localize(None)
    return int(ts.value // 1_000_000)


def utc_now() -> pd.Timestamp:
    return pd.Timestamp(time.time(), unit="s")
