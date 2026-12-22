import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John"],
    "Date": ["2026-01-10", "2026-02-15", "2026-03-20"]
}
df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
print(df)