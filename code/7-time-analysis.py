import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('feature_engineered_superstore.csv')
df['Order Date']=pd.to_datetime(df['Order Date'])
df['monthYear']=df['Order Date'].dt.to_period('M').dt.to_timestamp()

#monthly sales trend
sns.lineplot(data=df,x='monthYear', y='Sales', estimator='sum',errorbar=None)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('monthlySalesTrend.png')
plt.close()

#monthly profit trend
sns.lineplot(data=df, x='monthYear', y='Profit', estimator='sum', errorbar=None)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('monthlyProfitTrend.png')
plt.close()

#yearly sales
sns.barplot(data=df, x='Order Year', y='Sales', estimator='sum', errorbar=None, edgecolor='black')
plt.tight_layout()
plt.savefig('yearlySales.png')
plt.close()

#monthly sales by category

sns.lineplot(data=df, x='monthYear', y='Sales', estimator='sum', hue='Category', errorbar=None)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('monthlySalesByCategory.png',dpi=400)
plt.close()
