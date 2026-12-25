import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.boxplot(data=df,y="fare")
plt.title("Passanger Fare Distribution")
plt.show()