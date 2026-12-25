import pandas as np
import matplotlib.pyplot as plt
import seaborn as sns
df = sns.load_dataset("iris")
# 1. Correction matrix
corr = df[["sepal_length","sepal_width","petal_length","petal_width"]].corr()
print("\nCorrelation Matrix:")
print(corr)
# 2. Correlation Heatmap
plt.subplot(1,2,1)
sns.heatmap(corr,annot=True,cmap="coolwarm")
plt.title("Iris Correlation Heatmap")
# 3. Pair Plot
plt.subplot(1,2,2)
sns.pairplot(df,hue="species")
plt.tight_layout()
plt.show()
# 4. Analyze multiple numerical features
print("\Multiple Feature Analysis:")
print(df[["sepal_length", "sepal_width", "petal_length", "petal_width"]].describe())
# 5. Identify strongly correlated numerical features
print("\nStrong Correlations:")
correlation_pairs = corr.unstack()
correlation_pairs = correlation_pairs[
    correlation_pairs.index.get_level_values(0) <
    correlation_pairs.index.get_level_values(1)
]
print(correlation_pairs.abs().sort_values(ascending=False))