import numpy as np
import pandas as pd

from bitcoin_volatility_forecast.forecast_settings import ANNUALIZER
from bitcoin_volatility_forecast.realized_volatility import hourly_realized_vol as _rv_with_volume


def hourly_realized_vol(closes):
    """Every minute traded: the tests below that are not about volume."""
    return _rv_with_volume(closes, pd.Series(1.0, index=closes.index))


def _minutes(n_minutes, start="2026-01-01", minute_return=0.001):
    timestamps = pd.date_range(start, periods=n_minutes, freq="min", tz="UTC")
    prices = 100 * np.exp(np.arange(n_minutes) * minute_return)
    return pd.Series(prices, index=timestamps)


def test_constant_return_hour_matches_closed_form():
    # Assert on hour 1, an interior hour with exactly 60 returns. Hour 0
    # only has 59: diff() consumes the first price, and the return stamped
    # 01:00 (spanning 00:59-01:00) belongs to hour 1 by floor convention.
    closes = _minutes(121)  # covers hours 0 and 1 fully
    hourly = hourly_realized_vol(closes)
    assert hourly["n_minutes"].iloc[1] == 60
    expected = np.sqrt(60 * 0.001 ** 2) * ANNUALIZER
    assert abs(hourly["rv"].iloc[1] - expected) < 1e-9


def test_close_is_the_hours_last_minute():
    closes = _minutes(121)
    hourly = hourly_realized_vol(closes)
    # hour 1 spans minutes 60 to 119; its close is the price at minute 119
    assert hourly["close"].iloc[1] == closes.iloc[119]


def test_sparse_hour_is_nan():
    closes = _minutes(61)
    sparse = closes.drop(closes.index[10:40])  # 30 minutes removed from hour 0
    hourly = hourly_realized_vol(sparse)
    assert np.isnan(hourly["rv"].iloc[0])


def test_missing_hour_appears_as_nan_row():
    first_closes = _minutes(61)
    later_closes = _minutes(61, start="2026-01-01 03:00")
    hourly = hourly_realized_vol(pd.concat([first_closes, later_closes]))
    assert pd.isna(hourly.loc["2026-01-01 01:00+00:00", "rv"])


def test_halt_minutes_with_zero_volume_do_not_count_as_calm():
    # A trading halt from 01:04 to 02:13: Coinbase serves zero-volume
    # candles repeating the last traded price. Hour 1 has only 4 traded
    # returns and hour 2 has 47, so hour 1 is NaN, never an rv of 0.
    closes = _minutes(240)
    volume = pd.Series(1.0, index=closes.index)
    halted = (closes.index >= "2026-01-01 01:05") & (closes.index < "2026-01-01 02:13")
    closes[halted] = closes.loc["2026-01-01 01:04+00:00"]
    volume[halted] = 0.0
    hourly = _rv_with_volume(closes, volume)
    assert np.isnan(hourly.loc["2026-01-01 01:00+00:00", "rv"])
    assert np.isfinite(hourly["log_rv"].dropna()).all()
    # the halted hour keeps its close, the last traded price
    assert hourly.loc["2026-01-01 01:00+00:00", "close"] == closes.loc["2026-01-01 01:04+00:00"]


def test_fully_halted_hour_is_nan_with_a_close():
    closes = _minutes(240)
    volume = pd.Series(1.0, index=closes.index)
    halted = (closes.index >= "2026-01-01 01:00") & (closes.index < "2026-01-01 02:00")
    closes[halted] = closes.loc["2026-01-01 00:59+00:00"]
    volume[halted] = 0.0
    hourly = _rv_with_volume(closes, volume)
    assert np.isnan(hourly.loc["2026-01-01 01:00+00:00", "rv"])
    assert hourly.loc["2026-01-01 01:00+00:00", "close"] == closes.loc["2026-01-01 00:59+00:00"]


def test_return_across_a_gap_is_not_a_one_minute_return():
    # Hour 1 loses minutes 01:05 to 01:09 and the price jumps 5% across
    # the gap. Their five returns go with them, and the 01:10 return spans
    # the gap, so it is dropped too: hour 1 keeps 54 returns and its rv
    # matches 54 quiet returns, with no trace of the jump.
    closes = _minutes(180)
    gap = (closes.index >= "2026-01-01 01:05") & (closes.index < "2026-01-01 01:10")
    after_gap = closes.index >= "2026-01-01 01:10"
    closes[after_gap] *= 1.05
    closes = closes[~gap]
    hourly = hourly_realized_vol(closes)
    assert hourly.loc["2026-01-01 01:00+00:00", "n_minutes"] == 54
    expected = np.sqrt(54 * 0.001 ** 2) * ANNUALIZER
    assert abs(hourly.loc["2026-01-01 01:00+00:00", "rv"] - expected) < 1e-9
