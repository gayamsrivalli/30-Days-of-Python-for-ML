import pandas as pd
data = {
    "Name": ['Ram','Laxman','Bharath'],
    "marks": [95,90,85],
    "Age": [22,21,20]
}
df = pd.DataFrame(data)
print(df)