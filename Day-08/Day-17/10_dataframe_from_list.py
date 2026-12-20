import pandas as pd
data = [
    ["Ram",20,95],
    ["Laxman",19,90],
    ["Bharath",18,85]
]
df = pd.DataFrame(data,columns = ["Name","Age","Marks"])
print(df)