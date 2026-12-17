# Daily record (generated)

Forecast days scored: 135. Resolved rows: 25848. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    132 |         0.1071 | 0.3325 |  0.4681 |  0.8681 |                 0.2246 |      0.1951 |      0.3193 |
| gbm                  |    135 |         0.1094 | 0.3364 |  0.4364 |  0.8247 |                 0.2143 |      0.1907 |      0.335  |
| sarima               |    135 |         0.1164 | 0.36   |  0.558  |  0.9086 |                 0.1609 |      0.2264 |      0.2105 |
| har_seasonal         |    135 |         0.1227 | 0.387  |  0.4571 |  0.8741 |                 0.119  |      0.237  |      0.1733 |
| har                  |    135 |         0.1256 | 0.397  |  0.4846 |  0.8793 |                 0.108  |      0.2407 |      0.1606 |
| prophet              |    135 |         0.1318 | 0.3963 |  0.5022 |  0.8404 |                 0.0414 |      0.2795 |      0.0253 |
| persistence          |    135 |         0.1417 | 0.4438 |  0.5219 |  0.9052 |                 0      |      0.2867 |      0      |
| seasonal_persistence |    135 |         0.154  | 0.476  |  0.4713 |  0.8744 |                -0.1201 |      0.313  |     -0.0914 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 55 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1142.

Matched on the 132 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.32) and 0.32 on the day-level error (0.18 to 0.46). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

