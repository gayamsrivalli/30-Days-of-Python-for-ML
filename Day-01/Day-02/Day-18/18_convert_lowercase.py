import pandas as pd
data = {
    "Name":[" Ram"," Laxman "," Sita ","  Bharath","Vishnu"],
    "Gender":["Male","Male","Female","Male","Male"],
    "Marks":[67,80,97,68,89]
}
df = pd.DataFrame(data)
df["Name"] = df["Name"].str.lower()
df["Gender"]=df["Gender"].str.lower()
print(df)