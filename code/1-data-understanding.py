import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('Sample - Superstore.csv', encoding='cp1252')

print('First 5 and last 5 rows: \n',df.head)
print('Shape of the dataset: \n',df.shape)
print('Columns and datatypes: \n',df.info())
print('Check if any row has any null value: \n',df.isnull().sum())
print('Check for duplicate rows: \n',df.duplicated().sum())
