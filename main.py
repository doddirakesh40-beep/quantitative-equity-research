
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

scripts = [
    "src/targets.py",
    "src/features.py",
    "src/evaluate.py",
    "src/correlation.py",
    "src/newey_west.py",
    "src/quintile_analysis.py",
    "src/turnover_analysis.py",
    "src/ic_stability.py",
    "src/robustness_check.py",
    "src/robustness_test.py",
]

def run_script(script):
    print(f"\n{'=' * 60}")
    print(f"RUNNING: {script}")
    print("=" * 60)

    subprocess.run(
        [sys.executable, str(ROOT / script)],
        cwd=ROOT,
        check=True
    )

def main():
    (ROOT / "output").mkdir(exist_ok=True)

    print("STARTING QUANT RESEARCH PIPELINE")

    for script in scripts:
        run_script(script)
def main():
    (ROOT / "output").mkdir(exist_ok=True)
    print("STARTING QUANT RESEARCH PIPELINE")

    for script in scripts:
        run_script(script)

    print("\nVALIDATING FINAL SIGNAL")

    from stock_signal import signal
    import pandas as pd

    prices = pd.read_parquet(ROOT / "data/data.parquet")
    result = signal(prices)

    required = {"day", "stock_id", "score"}

    assert set(result.columns) == required
    assert result["score"].notna().all()
    assert not result.duplicated(["day", "stock_id"]).any()

    print("Signal validation passed!")
    print("Signal shape:", result.shape)
    print(result.head())

    print("\n" + "=" * 60)
    print("ALL ANALYSIS SCRIPTS COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print("\n" + "=" * 60)
    print("ALL ANALYSIS SCRIPTS COMPLETED SUCCESSFULLY")
    print("=" * 60)

if __name__ == "__main__":
    main()
