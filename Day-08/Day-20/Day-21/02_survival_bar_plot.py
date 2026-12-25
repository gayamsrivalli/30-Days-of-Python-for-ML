import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.barplot(data=df,x="sex",y="survived")
plt.title("Passanger Survival by Gender")
plt.show()