import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv('feature_engineered_superstore.csv')

#heatmap

sns.heatmap(df[['Sales','Profit','Quantity','Discount','Shipping Duration','Profit Margin']].corr(), annot=True, cmap='coolwarm')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('heatmap.png',dpi=400)
plt.close()

#sales vs profit vs category

sns.scatterplot(x='Sales', y='Profit', hue='Category', data=df,palette='bright')
plt.savefig('salesVsProfitVsCategory.png',dpi=400)
plt.close()

#discount vs profit vs category

sns.scatterplot(x='Discount', y='Profit', hue='Category', data=df,palette='bright')

plt.savefig('discountVsProfitVsCategory.png', dpi=400)
plt.close()

#category vs segment vs sales

sns.barplot(x='Category', y='Sales', hue='Segment', data=df, estimator='sum', errorbar=None)
plt.grid()
plt.savefig('categoryVsSalesVsSegment.png')
plt.close()

#region vs profit vs category

sns.barplot(x='Region', y= 'Profit', hue='Category', data=df, estimator='sum', errorbar=None)
plt.grid()
plt.savefig('regionVsProfitVsCategory.png')
plt.close()


