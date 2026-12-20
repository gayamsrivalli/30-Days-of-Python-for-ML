import pandas as pd
data = {
    "Name":["Ram","Laxman","Bharath"],
    "Marks":[95,90,85]
}
df = pd.DataFrame(data)
df["Age"] = [21,20,19]
print(df)