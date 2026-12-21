import pandas as pd
data = {
    "Name":["Ram","Laxman","Sita","Bharath",],
    "Age" :[21,20,19,18],
    "Marks":[97,None,67,None]
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
print("\nIdentify Missing Values:")
print(df.isnull())