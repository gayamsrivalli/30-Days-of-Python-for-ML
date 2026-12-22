import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi"],
    "Department": ["CSE", "ECE", "CSE", "ECE"],
    "Python": [85, 90, 75, 80],
    "Java": [80, 85, 70, 75],
    "SQL": [90, 95, 80, 85]
}
df = pd.DataFrame(data)
result = pd.pivot_table(
    df,
    values = ["Python","Java","SQL"],
    index = "Department",
    aggfunc = "mean"
)
print(result)