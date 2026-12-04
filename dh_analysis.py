# 1. --- Imports and loading dataset ---

import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

path = BASE_DIR / "data" / "sfjv_dhs_data_2019.csv"

df = pd.read_csv(path, sep=";") # Load the semicolon-delimited Sønderborg operational dataset.

# 2. --- Find missing values or duplicates ---

print("NaN found (.sum operation):")
print(df.isna().sum())                      # Looks for NaN using boolean values of 1 or 0
print("Duplicates found (.sum operation):")
print(df.duplicated().sum())                # Looks for duplicates using boolean values of 1 or 0

# 3. --- Inspect for unusual conditions of supply and return heat ---

Timestamps = df.iloc[:, [0]].to_numpy()
T_supply = df.iloc[:, [2, 5, 8, 11, 14, 17, 20]].to_numpy()
T_return = df.iloc[:, [3, 6, 9, 12, 15, 18, 21]].to_numpy()

def op_cond(T_supply, T_return): 
    return T_supply < T_return

Abnormalities = op_cond(T_supply, T_return)

print("Abnormalities per plant:")
print(Abnormalities.sum(axis=0))
print("Abnormalities found at:")
print(np.where(Abnormalities))

Q_heat = df.iloc[:, [1, 4, 7, 10, 13, 16, 19]].to_numpy()
rows, plants = np.where(Abnormalities)

# 4. --- Gather results into a neat data frame that humans can easily understand ---

report = pd.DataFrame({
    "Row index": rows,
    "Plant": plants + 1,
    "Positive heat load": Q_heat[rows, plants] > 0,
    "Timestamp": Timestamps[rows, 0],
    "Supply temperature": T_supply[rows, plants],
    "Return temperature": T_return[rows, plants],
    "Heat load": Q_heat[rows, plants],
    "Temperature discrepancy, Delta_T": (
        T_return[rows, plants] - T_supply[rows, plants]
    )
})

# 5. --- Export analysis results ---

results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

report.to_excel(
    results_dir / "District_Heating_Analysis_2019.xlsx",
    index=False
)