import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
corr=df[["age","fare","pclass","survived"]].corr()
sns.heatmap(corr,annot=True,cmap="coolwarm")
plt.title("Titanic Correlation Heatmap")
plt.show()