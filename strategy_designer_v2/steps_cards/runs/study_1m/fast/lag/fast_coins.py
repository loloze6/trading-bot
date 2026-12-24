"""The order of the coins in fetch_lag.py, without loading the judge."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent / "limits"), str(H.parent)]
import fast; FIRST = ["BTC", "ETH", "XRP", "DOGE", "ADA", "LTC", "AVAX", "DOT", "ATOM", "FIL", "AAVE", "GRT"]; COINS = FIRST + [c for c in fast.COINS if c not in FIRST]
