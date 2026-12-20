import pandas as pd
data = {
    "Name":["Ram","Laxman","Bharath","sita"],
    "Marks":[95,87,65,90]
}
df = pd.DataFrame(data)
result = df.sort_values(by="Marks")
print(result)