import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John"],
    "Python": [80, 90, 70],
    "Java": [85, 95, 75],
    "SQL": [90, 80, 85]
}
df = pd.DataFrame(data)
result = df["Name"].unique()
print(result)