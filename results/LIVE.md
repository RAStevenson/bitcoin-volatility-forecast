# Daily record (generated)

Forecast days scored: 120. Resolved rows: 22968. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    117 |         0.1052 | 0.3273 |  0.4722 |  0.8722 |                 0.2326 |      0.1854 |      0.3362 |
| gbm                  |    120 |         0.1079 | 0.3346 |  0.4344 |  0.8365 |                 0.2206 |      0.1852 |      0.3376 |
| sarima               |    120 |         0.1154 | 0.3586 |  0.5531 |  0.9104 |                 0.1619 |      0.2226 |      0.2036 |
| har_seasonal         |    120 |         0.1228 | 0.3886 |  0.4486 |  0.8715 |                 0.1117 |      0.2341 |      0.1626 |
| prophet              |    120 |         0.1254 | 0.3815 |  0.5014 |  0.8479 |                 0.0819 |      0.2641 |      0.0553 |
| har                  |    120 |         0.1258 | 0.3983 |  0.4799 |  0.876  |                 0.1016 |      0.2379 |      0.149  |
| persistence          |    120 |         0.1412 | 0.4427 |  0.5219 |  0.9073 |                 0      |      0.2795 |      0      |
| seasonal_persistence |    120 |         0.1549 | 0.4786 |  0.467  |  0.8719 |                -0.1337 |      0.3171 |     -0.1344 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 40 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1114.

Matched on the 117 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.26 on the hourly pinball loss (95% interval 0.20 to 0.32) and 0.34 on the day-level error (0.20 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

