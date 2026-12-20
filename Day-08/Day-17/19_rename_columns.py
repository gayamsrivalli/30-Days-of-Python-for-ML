import pandas as pd
data = {
    "Name":["Ram","Laxman","Bharath"],
    "Marks":[95,87,65]
}
df = pd.DataFrame(data)
df = df.rename(columns={
    "Name":"Student_Name",
    "Marks":"Score"
})
print(df)