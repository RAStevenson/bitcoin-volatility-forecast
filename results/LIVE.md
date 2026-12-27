# Daily record (generated)

Forecast days scored: 145. Resolved rows: 27752. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    142 |         0.1066 | 0.3311 |  0.4639 |  0.865  |                 0.2205 |      0.1952 |      0.3162 |
| gbm                  |    145 |         0.1087 | 0.3337 |  0.4308 |  0.8186 |                 0.2114 |      0.1909 |      0.3314 |
| sarima               |    145 |         0.1152 | 0.3564 |  0.5627 |  0.9112 |                 0.1608 |      0.2229 |      0.2193 |
| har_seasonal         |    145 |         0.1213 | 0.383  |  0.4615 |  0.8775 |                 0.1196 |      0.234  |      0.1805 |
| har                  |    145 |         0.124  | 0.3919 |  0.4885 |  0.8841 |                 0.1102 |      0.2374 |      0.1685 |
| prophet              |    145 |         0.1304 | 0.395  |  0.498  |  0.8436 |                 0.041  |      0.283  |      0.009  |
| persistence          |    145 |         0.1401 | 0.4389 |  0.5259 |  0.9089 |                 0      |      0.2855 |      0      |
| seasonal_persistence |    145 |         0.1523 | 0.4715 |  0.473  |  0.8792 |                -0.118  |      0.3096 |     -0.0906 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 65 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1118.

Matched on the 141 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.24 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.32 on the day-level error (0.18 to 0.45). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

