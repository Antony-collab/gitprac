import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
 
 days =[ 'monday','tuesday','wednesday','thursday','friday']
 data =[12,5,9,3,6]

df = pd.DataFrame(data,index=days)
sns.set_style('darkgrid')
ax=df.plot(
 kind='pie'
 color=[ 'black,red,green,purple,maroon']
 figsize=(5,6)
)
ax.set_title('randys sleep')
ax.set_ylabel('sleep hours')
ax.set_xlabel(days)

plt.show()