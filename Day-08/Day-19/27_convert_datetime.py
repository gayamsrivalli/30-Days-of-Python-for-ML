import pandas as pd
data = {
    "Name":["Ram","Sita","John","Ravi"],
    "Date":["2026-01-10", "2026-02-15",
            "2026-03-20", "2026-04-25"]
}
df = pd.DataFrame(data)
print("Before Conversion:")
print(df.dtypes)
df["Date"] = pd.to_datetime(df["Date"])
print("\nAfter Conversion:")
print(df)
print(df.dtypes)
