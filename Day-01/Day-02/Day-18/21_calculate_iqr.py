import pandas as pd
data = pd.Series([10, 20, 30, 40, 50, 60, 70, 80])
Q1 = data.quantile(0.25)
Q3 = data.quantile(0.75)
IQR = Q3 - Q1
print(Q1)
print(Q3)
print(IQR)
