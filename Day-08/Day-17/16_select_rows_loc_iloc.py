import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 95]
}
df = pd.DataFrame(data)
print(df.loc[1])
print(df.iloc[0])
print(df.loc[1, "Name"])