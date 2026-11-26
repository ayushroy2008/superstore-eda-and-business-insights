import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df=pd.read_csv('feature_engineered_superstore.csv')

#top 10 customer by sales
top_customer=df.groupby('Customer Name')['Sales'].sum().nlargest(10).reset_index()
sns.barplot(data=top_customer, y='Customer Name', x='Sales', errorbar=None)
plt.title('Top 10 customers by Sales')
plt.tight_layout()
plt.savefig('top-customers.png')
plt.close()

#top 10 product by sales
top_product=df.groupby('Product Name')['Sales'].sum().nlargest(10).reset_index()
plt.figure(figsize=(15,6))
sns.barplot(data=top_product, y='Product Name', x='Sales', errorbar=None)
plt.title('Top 10 products by Sales')
plt.tight_layout()
plt.savefig('top-products.png',dpi=400)
plt.close()

#sales by sub category
sns.barplot(data=df, x='Sub-Category', y='Sales', estimator='sum', errorbar=None, edgecolor='Black')
plt.title('Sales by sub category')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('SalesBySubcat.png',dpi=400)
plt.close()

#profit by sub category
sns.barplot(data=df, x='Sub-Category', y='Profit', estimator='sum', errorbar=None, edgecolor='Black')
plt.title('Profit by sub category')
plt.xticks(rotation=45, ha='right')
plt.axhline(y=0, color='black', linewidth=1.5)
plt.tight_layout()
plt.savefig('ProfitBySubcat.png',dpi=400)
plt.close()

