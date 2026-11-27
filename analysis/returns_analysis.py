"""Return calculations for single stocks and portfolios."""
import pandas as pd


def daily_returns(close: pd.Series) -> pd.Series:
    return close.pct_change().dropna()


def cumulative_returns(close: pd.Series) -> pd.Series:
    return (close / close.iloc[0] - 1) * 100


def annualised_volatility(close: pd.Series, periods: int = 252) -> float:
    return float(daily_returns(close).std() * (periods ** 0.5) * 100)
