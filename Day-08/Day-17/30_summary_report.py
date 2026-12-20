import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 78, 95, 88]
}
df = pd.DataFrame(data)
print("========== STUDENT SUMMARY REPORT ==========")
print("\nTotal Students:", len(df))
print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
print("Highest Scorer:")
print(df.loc[df["Marks"].idxmax()])
print("\nAge Statistics:")
print(df["Age"].describe())
print("\nComplete Dataset:")
print(df)