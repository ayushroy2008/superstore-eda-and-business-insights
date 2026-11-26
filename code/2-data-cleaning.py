import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('Sample - Superstore.csv',encoding='cp1252')
print('Checking missing values:\n',df.isnull().sum())
print('Checking duplicate values:\n',df.duplicated().sum())
print('Checking if sales has any negative numbers:\n',(df['Sales']<0.0).sum())
print('Checking if profit has any negative values:\n',(df['Profit']<0.0).sum())
print('Checking if discount is outside range:\n',((df['Discount']>0.8)|(df['Discount']<0.0)).sum())
df['Order Date']=pd.to_datetime(df['Order Date'], errors='coerce')
df['Ship Date']=pd.to_datetime(df['Ship Date'], errors='coerce')
#print(df.info())
print('Checking for invalid order date\n',df['Order Date'].isna().sum())
print('Checking for invalid ship date\n',df['Ship Date'].isna().sum())

