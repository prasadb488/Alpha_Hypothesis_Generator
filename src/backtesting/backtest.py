"""Simple backtest harness wrapper using `backtesting` library.

This is minimal: user must implement strategy conversion to `backtesting` Strategy class.
"""
from backtesting import Backtest, Strategy


def run_backtest(df, strategy_cls, cash=100000, commission=0.0005):
    bt = Backtest(df, strategy_cls, cash=cash, commission=commission)
    stats = bt.run()
    return stats
