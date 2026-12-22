import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya", "Anu"],
    "Department": ["CSE", "ECE", "CSE", "ECE", "CSE", "ECE"],
    "Gender": ["Male", "Female", "Male", "Male", "Female", "Female"]
}
df = pd.DataFrame(data)
result = pd.crosstab(
    df["Department"],
    df["Gender"]
)
print(result)