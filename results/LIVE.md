# Daily record (generated)

Forecast days scored: 144. Resolved rows: 27560. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    141 |         0.1063 | 0.3303 |  0.466  |  0.8675 |                 0.2199 |      0.1932 |      0.3138 |
| gbm                  |    144 |         0.1087 | 0.3337 |  0.4317 |  0.82   |                 0.2091 |      0.1898 |      0.3265 |
| sarima               |    144 |         0.115  | 0.3551 |  0.5649 |  0.9123 |                 0.16   |      0.2199 |      0.2197 |
| har_seasonal         |    144 |         0.1212 | 0.3825 |  0.463  |  0.8784 |                 0.118  |      0.2319 |      0.1771 |
| har                  |    144 |         0.124  | 0.3916 |  0.4902 |  0.8845 |                 0.108  |      0.2355 |      0.1644 |
| prophet              |    144 |         0.1306 | 0.3953 |  0.498  |  0.8434 |                 0.036  |      0.282  |     -0.0005 |
| persistence          |    144 |         0.1398 | 0.4372 |  0.5289 |  0.9094 |                 0      |      0.2818 |      0      |
| seasonal_persistence |    144 |         0.1524 | 0.4716 |  0.4743 |  0.8786 |                -0.1229 |      0.3079 |     -0.0989 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 64 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1118.

Matched on the 140 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.24 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.31 on the day-level error (0.18 to 0.45). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

