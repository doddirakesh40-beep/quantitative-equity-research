
import pandas as pd
import numpy as np
import os
from scipy.stats import spearmanr

# Load feature dataset
df = pd.read_parquet("data/features.parquet")

os.makedirs("output", exist_ok=True)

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

targets = [
    "target_1d",
    "target_5d",
    "target_21d",
    "target_63d",
    "target_126d"
]

all_results = []

# Test every feature against every target
for feature in features:
    for target in targets:

        daily_ics = []

        for day, group in df.groupby("day"):

            valid = group[[feature, target]].dropna()

            if len(valid) >= 10:
                ic, _ = spearmanr(
                    valid[feature],
                    valid[target]
                )

                if np.isfinite(ic):
                    daily_ics.append({
                        "day": day,
                        "IC": ic
                    })

        ic_df = pd.DataFrame(daily_ics)

        if ic_df.empty:
            continue

        # Divide the actual dataset day indices into
        # consecutive 250-trading-day blocks
        ic_df["block"] = (
            (ic_df["day"] - 1) // 250
        ) + 1

        for block, group in ic_df.groupby("block"):

            mean_ic = group["IC"].mean()
            std_ic = group["IC"].std()

            icir = (
                mean_ic / std_ic
                if std_ic > 0 else np.nan
            )

            all_results.append({
                "feature": feature,
                "target": target,
                "block": block,
                "start_day": group["day"].min(),
                "end_day": group["day"].max(),
                "valid_days": len(group),
                "mean_IC": mean_ic,
                "IC_std": std_ic,
                "ICIR": icir
            })

# Save results
results = pd.DataFrame(all_results)

results.to_csv(
    "output/all_features_ic_stability.csv",
    index=False
)

print("\nIC STABILITY RESULTS")
print("--------------------")

print(
    results.sort_values(
        ["target", "feature", "block"]
    ).round(4).to_string(index=False)
)

print("\nTotal feature-target-block combinations:", len(results))
print("Results saved to output/all_features_ic_stability.csv")
