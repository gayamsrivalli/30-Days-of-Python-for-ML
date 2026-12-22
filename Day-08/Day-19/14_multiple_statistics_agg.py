import pandas as pd
data = {
    "Name":["Ram","Sita","John","Ravi","Priya"],
    "Department":["CSE","ECE","CSE","IT","CSE"],
    "Marks":[85,90,65,75,95]
}
df = pd.DataFrame(data)
result = df.groupby("Department")["Marks"].agg(
    ["mean","sum","min","max","count"])
print("Department-wise Statistics: ")
print(round(result,2))