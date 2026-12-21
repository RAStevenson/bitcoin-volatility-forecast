"""Realized volatility from 1-minute closes, defined for a clock hour as
the square root of the summed squared 1-minute log returns inside that
hour, scaled by ANNUALIZER = sqrt(365 * 24) into annualized volatility
units. The hourly frame is indexed in UTC and carries log_rv, the natural
log of that annualized rv, which is the target the models forecast, and
close, the last 1-minute close inside the hour, which the daily forecast scoring
uses to measure the day's price move."""

import numpy as np
import pandas as pd

from bitcoin_volatility_forecast.forecast_settings import ANNUALIZER, MIN_MINUTES_PER_HOUR


def hourly_realized_vol(minute_close, minute_volume):
    """Hourly realized vol from 1-min closes.

    rv = sqrt(sum of squared 1-min log returns in the hour), annualized.
    Only minutes with traded volume enter the returns. During a trading
    halt Coinbase serves zero-volume candles that repeat the last traded
    price, and counting them would report the halt as a perfectly calm
    hour (rv of 0, log_rv of minus infinity). A return also counts only
    when its two closes are one minute apart, so the price move across a
    gap is not charged to a single minute. Hours with fewer than
    MIN_MINUTES_PER_HOUR returns are NaN rather than silently quiet: a
    data gap must not masquerade as low volatility. The close column
    keeps the hour's last minute close whenever any minute exists, traded
    or not, since a halted market's price is its last trade.
    """
    traded_close = minute_close[minute_volume > 0]
    minute_return = np.log(traded_close).diff()
    minutes_apart = traded_close.index.to_series().diff()
    minute_return = minute_return[minutes_apart == pd.Timedelta(minutes=1)]
    return_hour = minute_return.index.floor("h")
    sum_of_squares = minute_return.pow(2).groupby(return_hour).sum()
    n_minutes = minute_return.groupby(return_hour).count()
    hourly = pd.DataFrame({"rv": np.sqrt(sum_of_squares) * ANNUALIZER,
                           "n_minutes": n_minutes})
    close = minute_close.groupby(minute_close.index.floor("h")).last()
    hourly = hourly.reindex(close.index)  # hours with no traded return still keep a close
    hourly["n_minutes"] = hourly["n_minutes"].fillna(0).astype(int)
    hourly.loc[hourly["n_minutes"] < MIN_MINUTES_PER_HOUR, "rv"] = np.nan
    hourly["log_rv"] = np.log(hourly["rv"])
    hourly["close"] = close
    every_hour = pd.date_range(hourly.index.min(), hourly.index.max(), freq="h", tz="UTC")
    return hourly.reindex(every_hour)  # absent hours become explicit NaN rows
