import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.scatterplot(data=df,x="age",y="fare")
plt.title("Age vs Fare")
plt.show()