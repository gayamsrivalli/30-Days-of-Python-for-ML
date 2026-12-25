import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.histplot(data=df,x="age")
plt.title("Distribution of Passanger Ages")
plt.show()