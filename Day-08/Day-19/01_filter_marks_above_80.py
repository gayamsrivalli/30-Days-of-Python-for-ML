import pandas as pd
data = {
    "Name":["Ram","Sita","John","Ravi","Priya"],
    "Deptartment":["CSE","ECE","CSE","IT","CSE"],
    "Marks":[85,90,65,75,95]
}
df = pd.DataFrame(data)
result = df[df["Marks"]>80]
print("Students scoring above 80: ")
print(result)