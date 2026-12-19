import pandas as pd
data = {
    "Python": 90,
    "Java": 85,
    "SQL": 80,
    "C": 75
}
s = pd.Series(data)
print("Pandas Series:")
print(s)