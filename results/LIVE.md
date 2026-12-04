# Daily record (generated)

Forecast days scored: 122. Resolved rows: 23352. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    119 |         0.1072 | 0.3327 |  0.4692 |  0.869  |                 0.2219 |      0.1928 |      0.3206 |
| gbm                  |    122 |         0.1106 | 0.342  |  0.431  |  0.8303 |                 0.204  |      0.195  |      0.3131 |
| sarima               |    122 |         0.1169 | 0.3628 |  0.5509 |  0.9057 |                 0.155  |      0.2279 |      0.1972 |
| har_seasonal         |    122 |         0.1246 | 0.3937 |  0.4447 |  0.8678 |                 0.1035 |      0.2415 |      0.1493 |
| har                  |    122 |         0.1276 | 0.4035 |  0.4764 |  0.8719 |                 0.0936 |      0.2457 |      0.1345 |
| prophet              |    122 |         0.128  | 0.3884 |  0.4976 |  0.8419 |                 0.0671 |      0.2705 |      0.0473 |
| persistence          |    122 |         0.1418 | 0.4447 |  0.5212 |  0.9061 |                 0      |      0.2839 |      0      |
| seasonal_persistence |    122 |         0.1568 | 0.4837 |  0.4655 |  0.8675 |                -0.1441 |      0.3197 |     -0.1262 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 42 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1192.

Matched on the 119 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.19 to 0.31) and 0.32 on the day-level error (0.18 to 0.46). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

