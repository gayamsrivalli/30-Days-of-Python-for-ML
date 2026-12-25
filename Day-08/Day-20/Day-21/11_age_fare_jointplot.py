import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.jointplot(data=df,x="age",y="fare")
plt.show()