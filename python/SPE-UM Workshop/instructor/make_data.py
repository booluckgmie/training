import sys
import numpy as np
import pandas as pd

out = sys.argv[1]
rng = np.random.default_rng(2026)
days = pd.date_range("2020-01-01", "2022-12-31", freq="D")
t = np.arange(len(days))

# well: (qi bbl/d, annual-ish decline D per day, watercut breakthrough day, uptime prob)
wells = {
    "W-01": (4200, 0.0011, 900, 0.97),
    "W-02": (3600, 0.0009, 950, 0.96),
    "W-03": (3900, 0.0010, 1000, 0.45),   # low uptime -> the "lazy" well
    "W-04": (3000, 0.0008, 1000, 0.96),   # reported in Sm3 (unit trap)
    "W-05": (4000, 0.0012, 380, 0.97),    # early water breakthrough -> the "sick" well
    "W-06": (2500, 0.0007, 1050, 0.95),
}

rows = []
for w, (qi, D, bt, up) in wells.items():
    hours = np.where(rng.random(len(t)) < up, 24, rng.integers(0, 20, len(t))).astype(float)
    q = qi * np.exp(-D * t) * (hours / 24) * rng.normal(1, 0.03, len(t))
    wc = 0.05 + 0.9 / (1 + np.exp(-(t - bt) / 90))      # logistic water cut
    wc = np.clip(wc + rng.normal(0, 0.01, len(t)), 0.01, 0.97)
    water = q * wc / (1 - wc)
    gas = q * rng.normal(0.9, 0.05, len(t))             # Mscf/d, GOR-ish
    unit = "Sm3" if w == "W-04" else "bbl"
    if unit == "Sm3":
        q, water = q / 6.2898, water / 6.2898
    rows.append(pd.DataFrame({"DATEPRD": days, "WELL": w, "HOURS_ON": hours,
                              "OIL": q.round(1), "WATER": water.round(1),
                              "GAS_MSCF": gas.round(1), "OIL_UNIT": unit}))
df = pd.concat(rows, ignore_index=True)

# ---- plant the traps ----
# 1. messy well names
idx = rng.choice(df.index, 180, replace=False)
variants = {"W-01": ["w-01", "W01", " W-01 "], "W-02": ["w-02", "W02"], "W-03": ["W03", "w-03 "],
            "W-04": ["w-04", "W04"], "W-05": ["W05", "w-05", " W-05"], "W-06": ["W06", "w-06"]}
for i in idx:
    df.at[i, "WELL"] = rng.choice(variants[df.at[i, "WELL"]])
# 2. mixed date formats (as text)
d = df["DATEPRD"].dt.strftime("%Y-%m-%d")
alt = rng.random(len(df)) < 0.25
d[alt] = df.loc[alt, "DATEPRD"].dt.strftime("%d-%b-%Y")
df["DATEPRD"] = d
# 3. missing values
for c in ["OIL", "WATER", "GAS_MSCF"]:
    df.loc[rng.choice(df.index, 90, replace=False), c] = np.nan
# 4. impossible negatives
df.loc[rng.choice(df.index, 8, replace=False), "OIL"] = -999.0
# 5. duplicated rows
df = pd.concat([df, df.sample(45, random_state=7)], ignore_index=True)
df = df.sample(frac=1, random_state=3).reset_index(drop=True)   # shuffle

df.to_csv(out, index=False)
print(df.shape)
