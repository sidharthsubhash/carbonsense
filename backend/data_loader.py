import pandas as pd
import os

csv_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "datasets",
    "vehicle_data.csv"
)

df = pd.read_csv(csv_path)

index = 0


def get_dataset_data():
    global index

    row = df.iloc[index % len(df)]
    index += 1

    return {
        "speed": int(row["speed"]),
        "rpm": int(row["rpm"]),
        "fuel_rate": float(row["fuel_rate"])
    }