import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya", "Anu"],
    "Department": ["CSE", "ECE", "CSE", "ECE", "CSE", "ECE"],
    "Gender": ["Male", "Female", "Male", "Male", "Female", "Female"],
    "Marks": [85, 90, 65, 75, 95, 88]
}
df = pd.DataFrame(data)
result = df.groupby("Department")["Marks"].transform("mean")
print(result)