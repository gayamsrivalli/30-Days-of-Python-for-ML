import pandas as pd
data = {
    "Department": [
        "CSE", "ECE", "CSE",
        "AIML", "ECE", "CSE"
    ]
}
df = pd.DataFrame(data)
result = df["Department"].value_counts()
print("Department Frequency:")
print(result)