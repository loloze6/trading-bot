How a backtest record is given to your function.

`bars` is a dict: `bars[coin][window]` is a pandas DataFrame of the record's bars, with the columns described in WHAT
A BACKTEST RECORDS. How returns, holding, t-statistics and differences are measured: see HOW THE WORKFLOW MEASURES.

Each bar's regime is in its columns `regime_trend` and `regime_agitation` (see WHAT A BACKTEST RECORDS): read it there;
a program never computes a regime from prices.
