
import pandas as pd
from scipy.stats import spearmanr

# Load the dataset containing features and targets
df = pd.read_parquet("data/features.parquet")

# Features we want to evaluate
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

# Future return targets
targets = [
    "target_1d",
    "target_5d",
    "target_21d",
    "target_63d",
    "target_126d"
]

# Store daily IC results
results = []

# Evaluate every feature against every target
for feature in features:

    for target in targets:

        daily_ics = []

        # Calculate Spearman correlation for each trading day
        for day, group in df.groupby("day"):

            # Remove rows with missing feature or target
            data = group[[feature, target]].dropna()

            # Need enough stocks to calculate a meaningful correlation
            if len(data) < 10:
                continue

            ic, p_value = spearmanr(
                data[feature],
                data[target]
            )

            if pd.notna(ic):
                daily_ics.append(ic)

        # Calculate average IC and ICIR
        mean_ic = pd.Series(daily_ics).mean()
        std_ic = pd.Series(daily_ics).std()

        icir = mean_ic / std_ic if std_ic != 0 else float("nan")

        results.append({
            "feature": feature,
            "target": target,
            "mean_IC": mean_ic,
            "ICIR": icir,
            "days_tested": len(daily_ics)
        })

# Convert results into a table
results_df = pd.DataFrame(results)

# Display results
print("\nFEATURE PREDICTIVE POWER")
print(results_df.to_string(index=False))

# Save results
results_df.to_csv("output/ic_results.csv", index=False)

print("\nIC results saved to output/ic_results.csv")
