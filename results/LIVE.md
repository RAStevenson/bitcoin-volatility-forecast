# Daily record (generated)

Forecast days scored: 149. Resolved rows: 28520. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    146 |         0.1064 | 0.3307 |  0.464  |  0.8652 |                 0.221  |      0.1954 |      0.3171 |
| gbm                  |    149 |         0.108  | 0.3321 |  0.431  |  0.8196 |                 0.2146 |      0.1888 |      0.3403 |
| sarima               |    149 |         0.1144 | 0.3533 |  0.5677 |  0.9127 |                 0.1652 |      0.2191 |      0.2345 |
| har_seasonal         |    149 |         0.1208 | 0.3815 |  0.4648 |  0.8794 |                 0.1221 |      0.2326 |      0.1873 |
| har                  |    149 |         0.1234 | 0.3896 |  0.4916 |  0.8856 |                 0.1136 |      0.2361 |      0.1753 |
| prophet              |    149 |         0.1308 | 0.3977 |  0.4916 |  0.8439 |                 0.0356 |      0.2889 |     -0.0093 |
| persistence          |    149 |         0.14   | 0.4385 |  0.5271 |  0.9088 |                 0      |      0.2862 |      0      |
| seasonal_persistence |    149 |         0.1513 | 0.4684 |  0.4765 |  0.8805 |                -0.1128 |      0.3056 |     -0.0736 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 69 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1103.

Matched on the 145 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.24 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.32 on the day-level error (0.19 to 0.45). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

