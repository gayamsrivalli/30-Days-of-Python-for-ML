import seaborn as sns
import matplotlib.pyplot as plt
data = {
    "Day":[1,2,3,4,5],
    "Sales":[100,150,120,180,200]
}
sns.lineplot(data=data,x="Day",y="Sales")
plt.title("Daily Sales")
plt.show()