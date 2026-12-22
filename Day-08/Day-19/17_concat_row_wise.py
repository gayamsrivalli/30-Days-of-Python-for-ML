import pandas as pd
df1 = pd.DataFrame({
    "Name":["Ram","Sita"],
    "Marks":[85,90]
})
df2 = pd.DataFrame({
    "Name":["John","Ravi"],
    "Marks":[75,80]
})
result = pd.concat([df1,df2],axis=0,ignore_index=True)
print(result)