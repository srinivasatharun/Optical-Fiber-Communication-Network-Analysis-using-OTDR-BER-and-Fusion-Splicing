"""Analyze attenuation measurements from the optical fiber splicing lab."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "splicing_loss_measurements.csv"
PLOT_DIR = ROOT / "results" / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    df = pd.read_csv(DATA)
    print("Splicing / transmission loss data")
    print(df)
    print("\nAverage attenuation by wavelength:")
    print(df.groupby("wavelength_nm")["attenuation_db"].mean())

    pivot = df.pivot(index="frequency", columns="wavelength_nm", values="attenuation_db")
    pivot.plot(kind="bar", figsize=(8, 5))
    plt.xlabel("Signal Type / Frequency")
    plt.ylabel("Attenuation (dB)")
    plt.title("Attenuation at 1310 nm and 1550 nm")
    plt.tight_layout()
    plt.savefig(PLOT_DIR / "attenuation_by_wavelength.png", dpi=300)


if __name__ == "__main__":
    main()
