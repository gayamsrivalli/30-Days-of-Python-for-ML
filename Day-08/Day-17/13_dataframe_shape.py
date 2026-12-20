import pandas as pd
data = {
    "Name": ["Ram", "Sita", "John", "Ravi"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 95]
}
df = pd.DataFrame(data)
print("Shape:",df.shape)
print("Number of rows:",df.shape[0])
print("Number of columns:",df.shape[1])

