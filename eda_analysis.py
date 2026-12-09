import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from pathlib import Path

df=pd.read_csv('EDA_Superstore_Practice.csv')

print(df.head())
print(df.shape)
print(df.columns)
print(df.info())

print(df.isnull().sum())
print(df.duplicated().sum())

numerical_columns=df.select_dtypes(include=['int64','float64']).columns
categorical_columns=df.select_dtypes(include=['object']).columns

print(numerical_columns)
print(categorical_columns)

print(df.describe())

print(df['Sales'].sum())
print(df['Sales'].mean())
print(df['Sales'].max())
print(df['Sales'].min())

print(df['Profit'].sum())
print(df['Profit'].mean())

category_sales=df.groupby('Category')['Sales'].sum()
print(category_sales.sort_values(ascending=False))

#outlier detection

plt.figure(figsize=(8,5))
plt.boxplot(df['Sales'])
plt.title('sales distribution and outliers')
plt.ylabel('sales')
plt.show()

#UNIVARIATE
#detect with IQR
Q1=df['Sales'].quantile(0.25)
Q3=df['Sales'].quantile(0.75)

IQR=Q3-Q1

lower_bound=Q1-1.5*IQR
upper_bound=Q3+1.5*IQR

outliers=df[
    (df['Sales']<lower_bound)|
    (df['Sales']>upper_bound)
]

print(lower_bound)
print(upper_bound)
print(len(outliers))
print(outliers[['Product_Name','Sales']])

plt.figure(figsize=(9,5))

plt.hist(df['Sales'],bins=20,edgecolor='black')

plt.title('distribution of sales')
plt.xlabel('sales')
plt.ylabel('frequency')
plt.show()

#BIVARIATE
plt.figure(figsize=(9,5))

plt.scatter(df['Sales'],df['Profit'],alpha=0.7)

plt.title('sales v\s profit')
plt.xlabel('sales')
plt.ylabel('profit')
plt.show()

#correlation analysis
correlation=df[['Sales','Profit','Quantity','Discount']].corr()
print(correlation)

plt.figure(figsize=(9,5))

sns.heatmap(correlation,annot=True,cmap='coolwarm',fmt='.2f')

plt.title('correlation heatmap')
plt.show()


plt.figure(figsize=(9,5))

sns.scatterplot(data=df,x='Discount',y='Profit',hue='Category')
plt.title('discount v\s profit by category')
plt.xlabel('discount')
plt.ylabel('profit')
plt.show()


df['Order_Date']=pd.to_datetime(df['Order_Date'])

monthly_sales=df.groupby(df['Order_Date'].dt.to_period('M'))['Sales'].sum()
print(monthly_sales)

plt.figure(figsize=(12,5))

monthly_sales.plot(kind='line',marker='o')

plt.title('monthly sales trend')
plt.xlabel('month')
plt.ylabel('total sales')
plt.xticks(rotation=45)
plt.show()


region_sales=df.groupby('Region')['Sales'].sum()

region_sales=region_sales.sort_values(ascending=True)

print(region_sales)

region_sales.plot(kind='bar',figsize=(8,5),edgecolor='black')
plt.title('sales by region')
plt.xlabel('region')
plt.ylabel('total sales')
plt.xticks(rotation=0)
plt.show()


customer_sales=(
    df.groupby('Customer_Name')['Sales'].sum().sort_values(ascending=False)
)

print('\nTop 10 customers:')
print(customer_sales.head(10))

customer_sales.head(10).sort_values().plot(kind='barh',figsize=(9,6),edgecolor='black')

plt.title('top 10 customers by sale')
plt.xlabel('total sales')
plt.ylabel('customer')
plt.show()


product_profit=(df.groupby('Product_Name')['Profit'].sum().sort_values(ascending=False))

print('\ntop 5 profitable product:')
print(product_profit.head(5))

print('\nbottom 5 products:')
print(product_profit.tail(5))

category_performance=df.groupby('Category')[['Sales','Profit']].sum()

print(category_performance)

category_performance.plot(kind='bar',figsize=(9,5),edgecolor='black')

plt.title('sales v\s profit by category')
plt.xlabel('category')
plt.ylabel('amount')
plt.show()


print('=========================BUSINESS INSIGHTS========================')

print('\n1. Total Revenue:',round(df['Sales'].sum(),2))
print('2.Total Profit:',round(df['Profit'].sum(),2))
print('3.Average Discount:',round(df['Discount'].mean(),2))
print('4.Most Profitable Category:',df.groupby('Category')['Sales'].sum().idxmax())
print('5.Highest Revenue Region:',df.groupby('Region')['Sales'].sum().idxmax())
print('6.Most Profitable Product:',df.groupby('Product_Name')['Sales'].sum().idxmax())
print('7.Highest Revenue Customer:',df.groupby('Customer_Name')['Sales'].sum().idxmax())


report = f"""
EXPLORATORY DATA ANALYSIS REPORT

1. Dataset Overview
Rows: {df.shape[0]}
Columns: {df.shape[1]}

2. Data Quality
Missing Values: {df.isnull().sum().sum()}
Duplicate Rows: {df.duplicated().sum()}

3. Financial Summary
Total Sales: {df['Sales'].sum():.2f}
Total Profit: {df['Profit'].sum():.2f}
Average Discount: {df['Discount'].mean():.2f}

4. Business Insights
Most Profitable Category:
{df.groupby('Category')['Profit'].sum().idxmax()}

Highest Revenue Region:
{df.groupby('Region')['Sales'].sum().idxmax()}

Most Profitable Product:
{df.groupby('Product_Name')['Profit'].sum().idxmax()}

Highest Revenue Customer:
{df.groupby('Customer_Name')['Sales'].sum().idxmax()}
"""

Path("EDA_Report.txt").write_text(report, encoding="utf-8")

print("EDA report created successfully!")