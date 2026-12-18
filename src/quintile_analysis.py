
import pandas as pd
import os

df = pd.read_parquet("data/features.parquet")

os.makedirs("output", exist_ok=True)

# Candidate signals and their matching target horizons
candidates = {
    "momentum_63": "target_126d",
    "momentum_21": "target_126d",
    "reversal_5": "target_5d",
    "reversal_1": "target_1d"
}

summary_results = []

for feature, target in candidates.items():

    daily_results = []

    for day, group in df.groupby("day"):

        valid = group[[feature, target]].dropna().copy()

        if len(valid) < 10:
            continue

        valid["quintile"] = pd.qcut(
            valid[feature].rank(method="first"),
            5,
            labels=False
        )

        returns = valid.groupby(
            "quintile",
            observed=True
        )[target].mean()

        if len(returns) == 5:
            returns.name = day
            daily_results.append(returns)

    daily_returns = pd.DataFrame(daily_results)
    daily_returns.index.name = "day"

    average_returns = daily_returns.mean()

    if len(average_returns) != 5:
        continue

    spread = average_returns.loc[4] - average_returns.loc[0]

    monotonic = all(
        average_returns.iloc[i] <= average_returns.iloc[i + 1]
        for i in range(4)
    )

    summary_results.append({
        "feature": feature,
        "target": target,
        "Q1": average_returns.loc[0],
        "Q2": average_returns.loc[1],
        "Q3": average_returns.loc[2],
        "Q4": average_returns.loc[3],
        "Q5": average_returns.loc[4],
        "top_bottom_spread": spread,
        "monotonic": monotonic,
        "trading_days": len(daily_returns)
    })

    daily_returns.to_csv(
        f"output/daily_quintile_{feature}.csv"
    )

    print(f"\n{feature} vs {target}")
    print("-------------------------")
    print(f"Q1: {average_returns.loc[0]:.4%}")
    print(f"Q2: {average_returns.loc[1]:.4%}")
    print(f"Q3: {average_returns.loc[2]:.4%}")
    print(f"Q4: {average_returns.loc[3]:.4%}")
    print(f"Q5: {average_returns.loc[4]:.4%}")
    print(f"Top-bottom spread: {spread:.4%}")
    print(f"Monotonic: {monotonic}")
    print(f"Trading days: {len(daily_returns)}")

summary_df = pd.DataFrame(summary_results)

summary_df.to_csv(
    "output/quintile_comparison.csv",
    index=False
)

print("\nCOMPARISON SUMMARY")
print("-------------------------")
print(summary_df.to_string(index=False))

print("\nResults saved in output folder.")
