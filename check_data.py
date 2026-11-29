from pathlib import Path

import pandas as pd

raw = Path(__file__).parent / "DATA" / "raw.csv"
df = pd.read_csv(raw) if raw.exists() else pd.DataFrame()

numbers = df.select_dtypes("number").columns.tolist()
texts = df.select_dtypes(exclude="number").columns.tolist()
good_names = all(c.islower() and " " not in c and "." not in c for c in df.columns)

checks = [
    (raw.exists(), "DATA/raw.csv exists"),
    (len(df) >= 50, f"{len(df)} rows (need 50 or more)"),
    (len(numbers) >= 1, f"number columns: {numbers}"),
    (len(texts) >= 1, f"text columns: {texts}"),
    (df.shape[1] <= 12, f"{df.shape[1]} columns (keep it to 12 or fewer)"),
    (good_names, "column names are lower case, with no spaces or dots"),
]
for ok, message in checks:
    print("PASS" if ok else "FAIL", "-", message)