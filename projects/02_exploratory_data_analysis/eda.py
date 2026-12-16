"""Explore a small synthetic sensor fixture and save local figures."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    data = pd.read_csv(ROOT / "datasets/raw/device_readings.csv")
    output_dir = ROOT / "datasets/processed"
    output_dir.mkdir(parents=True, exist_ok=True)
    data.info()
    print("missing fraction:\n", data.isna().mean().round(3))
    site_summary = data.groupby("site")["temperature_c"].describe().round(2)
    print("site summaries:\n", site_summary)
    sns.boxplot(data=data, x="site", y="temperature_c")
    plt.title("Synthetic temperature by site")
    plt.tight_layout()
    plt.savefig(output_dir / "temperature_by_site.png", dpi=120)
    plt.close()
    sns.lineplot(data=data, x="day", y="temperature_c", hue="device_id", marker="o")
    plt.title("Synthetic sensor readings over time")
    plt.tight_layout()
    plt.savefig(output_dir / "sensor_time_series.png", dpi=120)
    plt.close()
    print(f"Saved figures to {output_dir}")


if __name__ == "__main__":
    main()

