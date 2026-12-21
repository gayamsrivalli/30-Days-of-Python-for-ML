import pandas as pd

data = {
    "Name": ["Ram", "Sita", "John", "Ravi", "Priya"],
    "Age": [20, 21, 22, 19, 23],
    "Marks": [85, 90, 65, 75, 95]
}
df = pd.DataFrame(data)
print("Original Data: ")
print(df)
result=df[df["Marks"]>80]
print("\nStudents with marks greater than 80:")
print(result)