import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('feature_engineered_superstore.csv')

#sales vs profit

sns.scatterplot(data=df, x='Sales', y='Profit')
plt.grid()
plt.savefig('salesVsProfit.png')
plt.close()

#discount vs profit

sns.scatterplot(data=df, x='Discount', y='Profit')
plt.grid()
plt.savefig('discountVsProfit.png')
plt.close()

#quantity vs sales

sns.scatterplot(data=df, x='Quantity', y='Sales')
plt.grid()
plt.savefig('quantityVsSales.png')
plt.close()

#category vs profit

sns.barplot(data=df, x='Category', y='Profit', estimator='mean', errorbar=None,edgecolor='Black')
plt.savefig('catVsProfit.png')
plt.close()

#region vs sales

sns.barplot(data=df, x='Region', y='Sales', edgecolor='Black',estimator='sum',errorbar=None)
plt.savefig('regionVsSales.png')
plt.close()

#segment vs sales

sns.barplot(data=df, x='Segment', y='Sales', estimator='sum', errorbar=None, edgecolor='Black')
plt.savefig('segmentVsSales.png')
plt.close()

#shipmode vs ship duration

sns.boxplot(data=df, x='Ship Mode', y='Shipping Duration')
plt.savefig('shipmodVsDura.png', dpi=400)
plt.close()
