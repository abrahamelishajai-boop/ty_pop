import pandas as pd
import seaborn as sn
import matplotlib.pyplot as plt
ty_pop = pd.read_csv('ty_pop.csv')
# sn.histplot(ty_pop['popularity'], bins=20, kde=True)
# plt.title('Distribution of Track Popularity')
# plt.xlabel('Popularity')
# plt.ylabel('Frequency')



ty_pop.sort_values('popularity',ascending=False,inplace=True)
pd.set_option('display.max_columns',None)
ty_graph = sn.scatterplot(ty_pop.head(10),x='name',y='popularity')
ty_graph.set_xlabel('Name',fontsize=5)
plt.show()
#adsfasdf