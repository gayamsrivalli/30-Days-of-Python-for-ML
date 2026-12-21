import pandas as pd
data = {
    "Name":["Ram","Laxman","Sita","Bharath","Vishnu"],
    "Age" :[21,20,19,18,19],
    "Marks":[67,None,97,None,89]
}
df = pd.DataFrame(data)
df = df.rename(columns = {
    "Name":"Student Name",
    "Age":"Student Age",
    "Marks":"Student Marks"
})
print(df)