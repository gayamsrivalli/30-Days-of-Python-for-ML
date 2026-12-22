import pandas as pd
data = {
    "Name":["Ram","Sita","John","Ravi","Priya"],
    "Department":["CSE","ECE","CSE","IT","CSE"],
    "Marks":[85,90,65,75,95]
}
df = pd.DataFrame(data)
result = df.groupby("Department")
for department, group in result:
    print("\nDepartment: ",department)
    print(group)