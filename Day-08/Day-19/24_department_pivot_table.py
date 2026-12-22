import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya"],
    "Department": ["CSE", "ECE", "CSE", "ECE", "CSE"],
    "Marks": [85, 90, 65, 75, 95]
}
df = pd.DataFrame(data)
result = pd.pivot_table(
    df,
    values = "Marks",
    index = "Department",
    aggfunc = "mean"
)
print(result)