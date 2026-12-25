import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.pairplot(
    df[["age","fare","pclass","survived"]].dropna(),
    hue="survived"
)
plt.show()