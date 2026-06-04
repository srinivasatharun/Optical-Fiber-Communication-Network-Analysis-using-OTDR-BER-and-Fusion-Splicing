"""Analyze BER as a function of attenuation and received optical power."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "ber_measurements.csv"
PLOT_DIR = ROOT / "results" / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    df = pd.read_csv(DATA)

    print("BER measurement summary")
    print(df.describe())
    print("\nLowest BER row:")
    print(df.loc[df["ber"].idxmin()])
    print("\nHighest BER row:")
    print(df.loc[df["ber"].idxmax()])

    plt.figure(figsize=(8, 5))
    plt.semilogy(df["attenuation_db"], df["ber"], marker="o")
    plt.xlabel("Attenuation (dB)")
    plt.ylabel("Bit Error Rate (BER)")
    plt.title("BER vs Attenuation")
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig(PLOT_DIR / "ber_vs_attenuation.png", dpi=300)

    plt.figure(figsize=(8, 5))
    plt.semilogy(df["received_power_dbm"], df["ber"], marker="o")
    plt.xlabel("Received Power (dBm)")
    plt.ylabel("Bit Error Rate (BER)")
    plt.title("BER vs Received Optical Power")
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig(PLOT_DIR / "ber_vs_received_power.png", dpi=300)


if __name__ == "__main__":
    main()
