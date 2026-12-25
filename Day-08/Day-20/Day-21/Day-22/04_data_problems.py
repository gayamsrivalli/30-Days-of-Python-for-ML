import pandas as np
import matplotlib.pyplot as plt
import seaborn as sns
df = sns.load_dataset("iris")
corr = df[["sepal_length","sepal_width","petal_length","petal_width"]].corr()
# 1. Find missing values
print("\nMissing Values:")
print(df.isnull().sum())
# 2. Identify duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())
# 3. Detect potential outliers using IQR
Q1 = df["sepal_length"].quantile(0.25)
Q3 = df["sepal_length"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
outliers = df[
    (df["sepal_length"] < lower) |
    (df["sepal_length"] > upper)
]
print("\nPotential Outliers:")
print(outliers)
# 4. Check skewness
print("\nSkewness:")
print(df.select_dtypes(include="number").skew())
# 5. Dataset summary
print("\nEDA Summary")
print("Dataset Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("\nStatistical Summary:")
print(df.describe())
print("\nCorrelation Matrix:")
print(corr)