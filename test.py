import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


months = ['07/2019','08/2019','09/2019','10/2019','11/2019']
data = {
    'Searches':     [50, 53, 59, 56, 62],
    'Direct':       [39, 47, 42, 51, 51],
    'Social Media': [70, 80, 90, 87, 92]
}
df = pd.DataFrame(data, index=months)


sns.set_style("whitegrid")
ax = df.plot(
    kind='bar',
    color=['blue', 'green', 'yellow'],
    figsize=(7,5)
)


ax.set_title("Visitors by Web Traffic Sources", fontsize=14)
ax.set_xlabel("Month", fontsize=12)
ax.set_ylabel("Visitors (thousands)", fontsize=12)
ax.legend(title="Traffic Source")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
