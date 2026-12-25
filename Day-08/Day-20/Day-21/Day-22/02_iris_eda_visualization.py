import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
df = sns.load_dataset("iris")
# 1. Histogram
plt.subplot(3,3,1)
sns.histplot(data=df, x="sepal_length", bins=10)
plt.title("Sepal Length Distribution")
# 2. Box plot
plt.subplot(3,3,2)
sns.boxplot(data=df, y="sepal_length")
plt.title("Sepal Length Box Plot")
# 3. Count plot
plt.subplot(3,3,3)
sns.countplot(data=df, x="species")
plt.title("Count of Iris Species")
# 4. Analyze numerical distribution
print("Sepal Length Statistics:")
print(df["sepal_length"].describe())
print("\nSkewness:")
print(df["sepal_length"].skew())
plt.subplot(3,3,4)
sns.histplot(data=df, x="sepal_length", kde=True)
plt.title("Sepal Length Distribution")
# 5. Scatter plot
plt.subplot(3,3,5)
sns.scatterplot(
    data=df,
    x="sepal_length",
    y="petal_length",
    hue="species"
)
plt.title("Sepal Length vs Petal Length")
# 6. Correlation between two numerical columns
print("\nCorrelation:")
print(df["sepal_length"].corr(df["petal_length"]))
# 7. Compare petal length across species
plt.subplot(3,3,6)
sns.barplot(data=df, x="species", y="petal_length")
plt.title("Average Petal Length by Species")
# 8. Analyze sepal length versus petal length
print("\nSepal Length and Petal Length:")
print(df[["sepal_length", "petal_length"]].corr())
plt.subplot(3,3,7)
sns.regplot(data=df, x="sepal_length", y="petal_length")
plt.title("Sepal Length vs Petal Length")
# 9. Compare petal width and sepal length
plt.subplot(3,3,8)
sns.scatterplot(
    data=df,
    x="petal_width",
    y="sepal_length",
    hue="species"
)
plt.title("Petal Width vs Sepal Length")
plt.tight_layout()
plt.show()
# 10. Cross-tabulation
# Create categories from numerical columns for this example
df["sepal_size"] = pd.cut(
    df["sepal_length"],
    bins=3,
    labels=["Small", "Medium", "Large"]
)

print("\nCross Tabulation:")
print(pd.crosstab(df["species"], df["sepal_size"]))