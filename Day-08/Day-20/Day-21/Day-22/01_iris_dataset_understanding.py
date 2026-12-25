import pandas as pd
import seaborn as sns
#1.Load the Iris dataset
df = sns.load_dataset("iris")
#2. Display first and last five rows
print("First 5 rows:")
print(df.head())
print("\nLast 5 rows:")
print(df.tail())
#3.Find number of rows and columns
print("\nDataset Shape:")
print(df.shape)
#4.Display all columns names
print("\nColumn Names:")
print(df.columns)
#5.Display data types
print("\nData Types")
print(df.dtypes)
#6.Generate statistical summaries
print("\nStatistical summary:")
print(df.describe())
#7.Find unique values in categorical columns
print("\nUnique Values in Species:")
print(df["species"].unique())
# 8. Count unique values in each column
print("\nUnique Value Counts:")
print(df.nunique())
# 9. Calculate mean, median and mode
print("\nMean Sepal Length:", df["sepal_length"].mean())
print("Median Sepal Length:", df["sepal_length"].median())
print("Mode Sepal Length:", df["sepal_length"].mode())
#10 Calculate standard deviation and variance
print("Standard Deviation:")
print(df["sepal_length"].std())
print("\nVariance:")
print(df["sepal_length"].var())