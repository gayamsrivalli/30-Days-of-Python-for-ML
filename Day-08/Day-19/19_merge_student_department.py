import pandas as pd
students = pd.DataFrame({
    "ID": [1, 2, 3, 4],
    "Name": ["Ram", "Sita", "John", "Ravi"]
})
departments = pd.DataFrame({
    "ID": [1, 2, 3, 4],
    "Department": ["CSE", "ECE", "IT", "CSE"]
})
result = pd.merge(students,departments,on="ID")
print(result)