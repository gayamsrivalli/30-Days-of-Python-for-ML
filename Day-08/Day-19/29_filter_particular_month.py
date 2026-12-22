import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya"],
    "Date": ["2026-01-10", "2026-02-15",
             "2026-02-20", "2026-03-25", "2026-02-28"],
    "Sales": [1000, 1500, 2000, 1200, 1800]
}
df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])
result = df[df["Date"].dt.month==2]
print(result)