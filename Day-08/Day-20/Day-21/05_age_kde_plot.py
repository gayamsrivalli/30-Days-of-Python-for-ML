import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.kdeplot(data=df,x="age")
plt.title("Age Distribution")
plt.show()