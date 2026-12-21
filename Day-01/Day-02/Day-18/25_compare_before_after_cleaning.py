import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya"],
    "Marks": [85, 90, None, 75, 200]
}
df = pd.DataFrame(data)
print("Before Cleaning:")
print(df)
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
cleaned_df = df[
    (df["Marks"] >= lower) &
    (df["Marks"] <= upper)
]
print("\nAfter Cleaning:")
print(cleaned_df)
print("\nBefore Cleaning Shape:", df.shape)
print("After Cleaning Shape:", cleaned_df.shape)