import pandas as pd
data = {
    "Name":["Ram","Laxman","Sita","Bharath",],
    "Age" :[21,20,19,18],
    "Marks":[97,None,67,None]
}
df = pd.DataFrame(data)
df["Marks"] = df["Marks"].fillna(df["Marks"].median())
print(df)