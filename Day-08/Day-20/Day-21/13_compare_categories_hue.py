import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.countplot(data=df,x="class",hue="sex")
plt.title("Passanger Class by Gender")
plt.show()