import pandas as pd
data = {
    "Name":["Ram","Laxman","Bharath"],
    "Age": [20, 21, 19],
    "Marks":[95,90,85]
}
df = pd.DataFrame(data)
df = df.drop("Age",axis=1)
print(df)