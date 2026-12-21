import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi"],
    "Age": ["20", "21", "22", "23"]
}
df = pd.DataFrame(data)
print("Before Conversion:")
print(df)
print(df.dtypes)
df["Age"] = df["Age"].astype(float)
print("\nAfter Conversion:")
print(df)
print(df.dtypes)