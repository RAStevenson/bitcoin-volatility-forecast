# Daily record (generated)

Forecast days scored: 132. Resolved rows: 25272. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    129 |         0.1076 | 0.3341 |  0.4677 |  0.8669 |                 0.2242 |      0.1955 |      0.3251 |
| gbm                  |    132 |         0.1099 | 0.3381 |  0.4343 |  0.8254 |                 0.2143 |      0.1912 |      0.3401 |
| sarima               |    132 |         0.117  | 0.3624 |  0.554  |  0.9072 |                 0.1603 |      0.229  |      0.2095 |
| har_seasonal         |    132 |         0.1231 | 0.3883 |  0.4549 |  0.8722 |                 0.1195 |      0.237  |      0.182  |
| har                  |    132 |         0.1261 | 0.3982 |  0.4839 |  0.8772 |                 0.1085 |      0.2404 |      0.1702 |
| prophet              |    132 |         0.1329 | 0.3997 |  0.4975 |  0.8368 |                 0.0374 |      0.2836 |      0.0212 |
| persistence          |    132 |         0.1424 | 0.4458 |  0.5205 |  0.9037 |                 0      |      0.2897 |      0      |
| seasonal_persistence |    132 |         0.155  | 0.4788 |  0.4681 |  0.8725 |                -0.1221 |      0.3162 |     -0.0915 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 52 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1158.

Matched on the 129 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.32) and 0.33 on the day-level error (0.19 to 0.46). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

