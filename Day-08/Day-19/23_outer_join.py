import pandas as pd
students = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Ram", "Sita", "John"]
})
departments = pd.DataFrame({
    "ID": [1, 2, 4],
    "Department": ["CSE", "ECE", "CSE"]
})
result = pd.merge(students,departments,on="ID",how="outer")
print(result)