
import pandas as pd
import numpy as np
import statsmodels.api as sm
from scipy.stats import spearmanr

# Load feature data
df = pd.read_parquet("data/features.parquet")

features = [
    "momentum_5",
    "momentum_21",
    "momentum_63",
    "reversal_1",
    "reversal_5",
    "volatility_21",
    "volatility_63",
    "volume_ratio_21",
    "volume_momentum_5",
    "volume_volatility_21"
]

horizons = [1, 5, 21, 63, 126]

results = []

for feature in features:
    for horizon in horizons:

        target = f"target_{horizon}d"
        daily_ics = []

        # Calculate one Spearman IC for each day
        for day, group in df.groupby("day"):

            valid = group[[feature, target]].dropna()

            if len(valid) >= 10:
                ic, _ = spearmanr(
                    valid[feature],
                    valid[target]
                )

                if np.isfinite(ic):
                    daily_ics.append(ic)

        ic_values = np.array(daily_ics)

        if len(ic_values) > horizon:

            # Newey-West lag for overlapping returns
            nw_lag = horizon - 1

            # Estimate mean IC and Newey-West t-statistic
            model = sm.OLS(
                ic_values,
                np.ones(len(ic_values))
            )

            fitted = model.fit(
                cov_type="HAC",
                cov_kwds={"maxlags": nw_lag}
            )

            mean_ic = ic_values.mean()
            nw_tstat = fitted.tvalues[0]

            results.append({
                "feature": feature,
                "target": target,
                "mean_IC": mean_ic,
                "Newey_West_tstat": nw_tstat,
                "NW_lag": nw_lag,
                "days_tested": len(ic_values)
            })

# Save results
results_df = pd.DataFrame(results)

results_df.to_csv(
    "output/newey_west_results.csv",
    index=False
)

print("\nNEWEY-WEST RESULTS")
print(results_df.round(4).to_string(index=False))

print("\nResults saved to output/newey_west_results.csv")
