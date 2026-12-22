import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya", "Anu"],
    "Department": ["CSE", "ECE", "CSE", "ECE", "CSE", "ECE"],
    "Marks": [85, 90, 65, 75, 95, 88]
}
df = pd.DataFrame(data)
result = df.groupby("Department")["Marks"].agg(
    Total_Students = "count",
    Average_Marks = "mean",
    Maximum_Marks = "max",
    Minimum_Marks = "min"
)
print("Department-wise Summary Report:")
print(result)