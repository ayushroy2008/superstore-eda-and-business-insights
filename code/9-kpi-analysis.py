import pandas as pd


df=pd.read_csv('feature_engineered_superstore.csv')

totalSales=df['Sales'].sum()
print('Total Sales: ',totalSales)

totalProfit=df['Profit'].sum()
print('Total Profits: ',totalProfit)

totalOrder=df['Order ID'].nunique()
print('Total Orders: ',totalOrder)

totalCustomer=df['Customer ID'].nunique()
print('Total Customers: ',totalCustomer)

averageOrder= totalSales/totalOrder
print('Average Order Value: ',averageOrder)

profitMarg=(totalProfit/totalSales)*100
print('Overall Profit Margin: ',profitMarg)

totQuan=df['Quantity'].sum()
print('Total Quantity Sold: ',totQuan)

avgDis=df['Discount'].mean()
print('Average Discount: ',avgDis)

avgShipDur=df['Shipping Duration'].mean()
print('Average Shipping Duration: ',avgShipDur)
