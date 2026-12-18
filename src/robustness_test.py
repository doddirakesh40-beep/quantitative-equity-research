
import pandas as pd

df = pd.read_parquet("data/features.parquet")

feature = "momentum_63"
target = "target_126d"

# Original IC
original_ic = (
    df.groupby("day")
    .apply(lambda x: x[feature].corr(x[target], method="spearman"))
    .mean()
)

# Winsorize momentum at the 1st and 99th percentiles
lower = df[feature].quantile(0.01)
upper = df[feature].quantile(0.99)

df["momentum_63_clipped"] = df[feature].clip(
    lower=lower,
    upper=upper
)

# IC after clipping
clipped_ic = (
    df.groupby("day")
    .apply(
        lambda x: x["momentum_63_clipped"].corr(
            x[target], method="spearman"
        )
    )
    .mean()
)

print("ROBUSTNESS TEST")
print("----------------")
print("Original mean IC:", original_ic)
print("Clipped mean IC:", clipped_ic)
print("Lower limit:", lower)
print("Upper limit:", upper)
