import pandas as pd
data = {
    "Name":["Ram","Laxman","Sita","Bharath","Vishnu"],
    "Gender":["M","M","F","Male","M"],
    "Marks":[67,80,97,68,89]
}
df = pd.DataFrame(data)
df["Gender"] = df["Gender"].replace("M","Male")
df["Gender"] = df["Gender"].replace("F","Female")
print(df)