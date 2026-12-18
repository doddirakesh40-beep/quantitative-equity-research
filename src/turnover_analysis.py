
import pandas as pd

df = pd.read_parquet("data/features.parquet")

feature = "momentum_63"
previous_top = set()
daily_turnovers = []

for day, group in df.groupby("day"):

    valid = group[[feature, "stock_id"]].dropna()

    if len(valid) < 10:
        continue

    # Rank stocks by momentum
    valid = valid.sort_values(feature, ascending=False)

    # Select top 20%
    top_count = max(1, int(len(valid) * 0.20))

    current_top = set(
        valid.head(top_count)["stock_id"]
    )

    if previous_top:

        # Stocks entering and leaving
        entering = len(current_top - previous_top)
        leaving = len(previous_top - current_top)

        # Two-sided turnover
        turnover = (
            entering + leaving
        ) / (2 * len(current_top))

        daily_turnovers.append({
            "day": day,
            "turnover": turnover
        })

    previous_top = current_top

# Calculate average turnover
turnover_df = pd.DataFrame(daily_turnovers)

average_turnover = turnover_df["turnover"].mean()

print("\nTOP QUINTILE TURNOVER")
print("-------------------------")
print("Average daily two-sided turnover:", f"{average_turnover:.2%}")
print("Number of days:", len(turnover_df))

turnover_df.to_csv(
    "output/daily_turnover.csv",
    index=False
)

print("\nResults saved successfully.")
