import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John"],
    "Marks": [85, 90, 78]
}
df = pd.DataFrame(data)
df.to_csv("output.csv", index=False)
print("Data exported successfully!")