"""Summarize OTDR events from the fiber-link experiment."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "otdr_events.csv"


def main() -> None:
    df = pd.read_csv(DATA)
    print("OTDR event summary")
    print(df.to_string(index=False))

    print("\nEvent counts:")
    print(df["event_type"].value_counts())


if __name__ == "__main__":
    main()
