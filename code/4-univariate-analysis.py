import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('feature_engineered_superstore.csv')


#Sales

print("Mean Sales: ",df['Sales'].mean())
print("Median Sales: ",df['Sales'].median())
print('Minimum Sales: ',df['Sales'].min())
print('Maximum Sales: ',df['Sales'].max())
print('Standard Deviation of Sales: ',df['Sales'].std())

plt.figure(figsize=(10,6))
sns.histplot(x='Sales',data=df,bins=50, kde=True)
plt.xlabel('Sales')
plt.ylabel('Frequency')
plt.title('Sales Histogram')
plt.tight_layout()
plt.savefig('sales_hist.png') 
plt.close()

plt.figure(figsize=(10,6))
sns.boxplot(x='Sales', data=df)
plt.savefig('sales_boxplot.png', dpi=400)
plt.close()

#profit

print('Mean of Profit: ',df['Profit'].mean())
print('Median of Profit: ',df['Profit'].median())
print('Minimum of Profit: ',df['Profit'].min())
print('Maximum of Profit: ',df['Profit'].max())
print('Standard Deviation of Profit: ',df['Profit'].std())

plt.figure(figsize=(10,6))
sns.histplot(x='Profit', data=df)
plt.xlabel('Profits')
plt.ylabel('Frequency')
plt.title('Profit histogram')
plt.tight_layout()
plt.savefig('profit_hist.png',dpi=400)
plt.close()

plt.figure(figsize=(10,6))
sns.boxplot(x='Profit', data=df)
plt.grid()
plt.tight_layout()
plt.savefig('profit_box.png',dpi=400)
plt.close()

#discount

print('Mean of Discount: ',df['Discount'].mean())
print('Median of Discount: ',df['Discount'].median())
print('Unique Values:\n',df['Discount'].value_counts().sort_index())
print('Unique Values:\n',df['Discount'].value_counts(normalize=True).sort_index()*100)

sns.countplot(x='Discount', data=df, edgecolor='black')
plt.grid()
plt.savefig('discount_count.png',dpi=400)
plt.close()

#quantity

print('Mean of quantity: ',df['Quantity'].mean())
print('Median of quantity: ',df['Quantity'].median())
print('Minimum of quantity: ',df['Quantity'].min())
print('Maximum of quantity: ',df['Quantity'].max())
print('Standard Deviation of quantity: ',df['Quantity'].std())

sns.histplot(data=df, x='Quantity', kde=True)
plt.xlabel('Quantity')
plt.ylabel('Frequency')
plt.title('Quantity frequency')
plt.tight_layout()
plt.savefig('quantity_hist.png')
plt.close()

sns.boxplot(data=df, x='Quantity')
plt.grid()
plt.savefig('quantity_box.png')
plt.close()

#category

print(df['Category'].value_counts())
print(df['Category'].value_counts(normalize=True)*100)

sns.countplot(data=df, x='Category',edgecolor='Black')
plt.savefig('category_count.png')
plt.close()

#sub-category

print(df['Sub-Category'].value_counts())
print(df['Category'].value_counts(normalize=True)*100)

plt.figure(figsize=(15,6))
sns.countplot(data=df, x='Sub-Category',edgecolor='Black')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('sub-cat_count.png')
plt.close()

#segment

print(df['Segment'].value_counts())
print(df['Segment'].value_counts(normalize=True)*100)


sns.countplot(data=df, x='Segment',edgecolor='Black')
plt.savefig('segment_count.png')
plt.close()


#region

print(df['Region'].value_counts())
print(df['Region'].value_counts(normalize=True)*100)


sns.countplot(data=df, x='Region',edgecolor='Black')
plt.savefig('region_count.png')
plt.close()

#ship mode

print(df['Ship Mode'].value_counts())
print(df['Ship Mode'].value_counts(normalize=True)*100)

sns.countplot(data=df, x='Ship Mode',edgecolor='Black')
plt.savefig('shipmode_count.png')
plt.close()


#profit margin

sns.histplot(data=df, x='Profit Margin')
plt.xlabel('Profit Margins')
plt.ylabel('Frequency')
plt.title('Profit Margin Histogram')
plt.tight_layout()
plt.savefig('profitmargin_hist.png',dpi=400)
plt.close()

#shipping duration

sns.countplot(data=df, x='Shipping Duration',edgecolor='Black')
plt.savefig('shipdur_count.png')
plt.close()
