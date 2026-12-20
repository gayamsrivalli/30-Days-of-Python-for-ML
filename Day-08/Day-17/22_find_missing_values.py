import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi"],
    "Marks": [85, None, 78, None],
    "Age": [20, 21, None, 22]
}
df = pd.DataFrame(data)
print("Missing Values:")
print(df.isnull())
print("\nMissing Values Count:")
print(df.isnull().sum())