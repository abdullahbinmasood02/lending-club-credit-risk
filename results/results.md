# Results (sample_loans.csv)

Loans: **100,000** | resolved: **100,000** | charge-off rate: **15.8%**

## Default ladder: grade

| grade   |   loans |   default_rate |   avg_loan |   avg_rate |   exp_loss_share_pct |
|:--------|--------:|---------------:|-----------:|-----------:|---------------------:|
| G       |    1014 |           33.1 |    14003.4 |       26.7 |                  2.1 |
| F       |    1980 |           31   |    14192.1 |       24.1 |                  3.9 |
| E       |    7049 |           27.7 |    14157.6 |       20.8 |                 12.4 |
| D       |   14922 |           23.5 |    14070.4 |       17.6 |                 22.1 |
| C       |   27313 |           17.4 |    14182.8 |       14   |                 30.1 |
| B       |   28792 |           12.2 |    14037.6 |       10.8 |                 22.1 |
| A       |   18930 |            6.2 |    14189.6 |        7.1 |                  7.4 |

## Default ladder: purpose

| purpose            |   loans |   default_rate |   avg_loan |   avg_rate |   exp_loss_share_pct |
|:-------------------|--------:|---------------:|-----------:|-----------:|---------------------:|
| small_business     |    4009 |           26.3 |    14319.3 |       13.2 |                  6.7 |
| major_purchase     |    4999 |           16.2 |    14339   |       13.2 |                  5.2 |
| credit_card        |   20907 |           15.5 |    14106.9 |       13.1 |                 20.4 |
| debt_consolidation |   47179 |           15.5 |    14096.1 |       13.1 |                 45.9 |
| other              |    7947 |           15.4 |    13970.2 |       13.1 |                  7.6 |
| home_improvement   |    8900 |           15.1 |    14363.2 |       13.2 |                  8.6 |
| car                |    3021 |           14.6 |    13791   |       13   |                  2.7 |
| medical            |    3038 |           14.5 |    14034.4 |       13   |                  2.8 |

## Default ladder: dti_band

| dti_band   |   loans |   default_rate |   avg_loan |   avg_rate |   exp_loss_share_pct |
|:-----------|--------:|---------------:|-----------:|-----------:|---------------------:|
| very high  |   19979 |           17.9 |    14073.6 |       13.1 |                 22.4 |
| high       |   20007 |           16.7 |    14027.2 |       13.2 |                 20.9 |
| mid        |   19991 |           15.9 |    14153.2 |       13.1 |                 20.1 |
| low        |   20011 |           14.6 |    14181.5 |       13.1 |                 18.6 |
| very low   |   20012 |           14.2 |    14174.8 |       13.1 |                 18   |

## Default ladder: term

| term      |   loans |   default_rate |   avg_loan |   avg_rate |   exp_loss_share_pct |
|:----------|--------:|---------------:|-----------:|-----------:|---------------------:|
| 60 months |   28055 |           16   |    14103   |       13.2 |                 28.2 |
| 36 months |   71945 |           15.8 |    14129.6 |       13.1 |                 71.8 |

## Default ladder: verification_status

| verification_status   |   loans |   default_rate |   avg_loan |   avg_rate |   exp_loss_share_pct |
|:----------------------|--------:|---------------:|-----------:|-----------:|---------------------:|
| Verified              |   30745 |           16.1 |    14089.4 |       13.2 |                 31.2 |
| Source Verified       |   37425 |           15.8 |    14078.7 |       13.1 |                 37.1 |
| Not Verified          |   31830 |           15.7 |    14204.7 |       13.1 |                 31.7 |
