import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya", "Anu"],
    "Marks": [85, 90, 78, 95, 88, 92]
}
df = pd.DataFrame(data)
print(df.head()) # display the first five rows by default
