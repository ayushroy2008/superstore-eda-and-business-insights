import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('Sample - Superstore.csv', encoding='cp1252')

df['Order Date']=pd.to_datetime(df['Order Date'])
df['Order Year']=df['Order Date'].dt.year
df['Order Month']=df['Order Date'].dt.month
df['Month Name']=df['Order Date'].dt.month_name()
df['Order Quarter']=df['Order Date'].dt.quarter
df['Order Day']=df['Order Date'].dt.day
df['Order Weekday']=df['Order Date'].dt.day_name()

df['Ship Date']=pd.to_datetime(df['Ship Date'])
df['Shipping Duration']=(df['Ship Date']-df['Order Date']).dt.days

df['Profit Margin']=(df['Profit']/df['Sales'])*100

print(df.head())
df.to_csv('feature_engineered_superstore.csv',index=False)
