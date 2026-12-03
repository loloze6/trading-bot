"""Trading Bot entry point — CLI dispatcher only."""

import argparse
import sys

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Trading Bot Control - Execute various bot functions",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py live_check --symbol BTCUSD                       # Kraken Futures reachable? account (read-only)
  python main.py run_live --run NAME --strategy PATH --symbol BTCUSD   # start a live run (new folder)
  python main.py run_live --run NAME                              # restart an existing live run
  python main.py run_portfolio --portfolio P.json --run NAME --mode backtest --bars own --period windows \
         --windows w27-w30 --start-value 10000                    # a portfolio run (live/portfolio_run.py)
  python main.py simulate                                         # Run backtest simulation
  python main.py visualize_data                                   # Visualize historical data
        """,
    )
    parser.add_argument(
        "function",
        choices=[
            "run_live",
            "live_check",
            "run_portfolio",
            "visualize_data",
            "simulate",
            "analyze_past_data",
        ],
        help="Specify the function to run",
    )
    parser.add_argument("--run", help="run_live: the run's name (folder live_runs/<name>/)")
    parser.add_argument("--strategy", help="run_live: strategy config file (first start of a run)")
    parser.add_argument("--symbol", help="run_live / live_check: coin as in the research, e.g. BTCUSD")
    parser.add_argument("--portfolio", help="run_portfolio: the portfolio.json to trade")
    parser.add_argument("--mode", choices=["backtest", "mock", "paper", "live"], help="run_portfolio: the mode")
    parser.add_argument("--bars", choices=["own", "1h"], help="run_portfolio backtest: each its own bar size, or 1h")
    parser.add_argument("--period", choices=["windows", "continuous"], help="run_portfolio backtest: the period")
    parser.add_argument("--windows", help="run_portfolio backtest: research windows by number, e.g. w27-w30")
    parser.add_argument("--start-value", type=float, help="run_portfolio backtest, mock: the simulated account's start")
    parser.add_argument("--days", type=int, help="run_portfolio mock: the last N completed days")
    parser.add_argument("--workers", type=int, help="run_portfolio backtest, mock: processes computing the "
                                                    "instances (default: the machine's cores; 1: hour by hour)")

    args = parser.parse_args()

    try:
        if args.function == "run_live":
            if not args.run:
                parser.error("run_live needs --run NAME")
            from live.runner import start
            start(args.run, args.strategy, args.symbol)
        elif args.function == "run_portfolio":
            if not (args.portfolio and args.run and args.mode):
                parser.error("run_portfolio needs --portfolio, --run and --mode")
            if args.mode == "live":
                parser.error("mode 'live' is not built yet (live_preparation/02_modes.md)")
            if args.mode == "paper":
                import logging
                from live.portfolio_paper import start as paper
                from utils.logger import setup_logger
                setup_logger("trading_bot", "logs/portfolio_paper.log", logging.WARNING, console=True, mode="a")
                print(paper(args.portfolio, args.run))
                sys.exit(0)
            if args.mode == "backtest" and not (args.bars and args.period and args.windows and args.start_value):
                parser.error("mode backtest needs --bars, --period, --windows and --start-value")
            if args.mode == "mock" and not (args.days and args.start_value):
                parser.error("mode mock needs --days and --start-value")
            import logging
            from live import kraken, portfolio as pf
            from live.portfolio_run import run_backtest_mode, run_mock_mode
            from utils.logger import setup_logger
            setup_logger("trading_bot", "logs/portfolio_run.log", logging.WARNING, console=True)
            coins = pf.load(args.portfolio).coins
            ex = kraken.make_exchange("real", with_keys=False)
            steps = kraken.instrument_steps(coins, ex)
            import os
            workers = args.workers or os.cpu_count() or 1
            if args.mode == "backtest":
                print(run_backtest_mode(args.portfolio, args.run, args.bars, args.period, args.windows,
                                        args.start_value, steps, workers=workers))
            else:
                print(run_mock_mode(args.portfolio, args.run, args.days, args.start_value, steps, ex, workers=workers))
        elif args.function == "live_check":
            from live.runner import check
            check(args.symbol or "BTCUSD")
        else:
            from core.launcher import Launcher
            launcher = Launcher()
            getattr(launcher, args.function)()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"FATAL ERROR: {e}")
        sys.exit(1)
