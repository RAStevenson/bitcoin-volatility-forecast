# Daily record (generated)

Forecast days scored: 133. Resolved rows: 25464. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    130 |         0.1077 | 0.3345 |  0.4673 |  0.8663 |                 0.224  |      0.1965 |      0.3242 |
| gbm                  |    133 |         0.1101 | 0.3383 |  0.4336 |  0.823  |                 0.2137 |      0.1923 |      0.3389 |
| sarima               |    133 |         0.117  | 0.3621 |  0.5545 |  0.9073 |                 0.1615 |      0.2288 |      0.2131 |
| har_seasonal         |    133 |         0.1232 | 0.3887 |  0.4539 |  0.8722 |                 0.1197 |      0.238  |      0.1817 |
| har                  |    133 |         0.1261 | 0.3985 |  0.4828 |  0.8775 |                 0.1092 |      0.2414 |      0.1699 |
| prophet              |    133 |         0.1327 | 0.3994 |  0.4972 |  0.838  |                 0.0397 |      0.2825 |      0.0285 |
| persistence          |    133 |         0.1425 | 0.4466 |  0.5191 |  0.9038 |                 0      |      0.2908 |      0      |
| seasonal_persistence |    133 |         0.1548 | 0.4786 |  0.4677 |  0.8728 |                -0.1199 |      0.3161 |     -0.0868 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 53 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1161.

Matched on the 130 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.32) and 0.32 on the day-level error (0.19 to 0.46). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

