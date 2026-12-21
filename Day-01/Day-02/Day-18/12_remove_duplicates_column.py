import pandas as pd
data = {
    "Name":["Ram","Laxman","Sita","Ram","Vishnu"],
    "Age" :[21,20,19,21,19],
    "Marks":[67,None,97,67,89]
}
df = pd.DataFrame(data)
print(df.drop_duplicates(subset = ["Name"]))
