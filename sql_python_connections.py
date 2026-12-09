import mysql.connector
import pandas as pd

connection=mysql.connector.connect(
    host='localhost',
    user='root',
    port='3306',
    password='Newpassword123',
    database='sql_practice'
)

if connection.is_connected():
    print("successfully connected to MySQL!")

#creates a tool to execute SQL commands
cursor=connection.cursor()
#run SQL query
cursor.execute("SHOW TABLES")

for table in cursor.fetchall():
    print(table)

#cursor.close()
#connection.close()

#use SELECT
cursor.execute('SELECT * FROM customers')

results=cursor.fetchall()

for row in results:
    print(row)

cursor.execute('SELECT city FROM customers')

city= cursor.fetchall()

columns=[desc[0] for desc in cursor.description]

df=pd.DataFrame(city,columns=columns)

print(df)

print(df.head())
print(df.info())
print(df.describe())

#FILTER RECORDS
filtered_df=df[df['city']=='cities']
print(filtered_df)

#SORT RECORDS
sorted_df=df.sort_values(
    by='city',
    ascending=False
)
print(sorted_df)

#MISSING VALUE
print(df.isnull().sum())

#DUPLICATED RECORDS
print(df.duplicated().sum())

#NUMERICAL AVERAGES
print(df.select_dtypes(include='number').mean())

#SQL AGGREGATION
cursor.execute(
    """SELECT COUNT(*) AS total_records 
    FROM customers"""
)

result=cursor.fetchone()
print("total records:",result[0])

cursor.execute("""
SELECT AVG(customer_id)
FROM customers"""
)

print("average record:",cursor.fetchone()[0])

cursor.execute(""" 
SELECT city,COUNT(*) 
FROM customers
GROUP BY city """
)

for row in cursor.fetchall():
    print("groupieee",row)


df.to_csv('customer_sales_report.csv',index=False)
print('CSV file exported successfully!')

#SQL JOIN 

query="""
SELECT customers.customer_id,
customers.customer_name,
sales.order_id
FROM customers
INNER JOIN sales
ON customers.customer_name=sales.customer_name"""

cursor.execute(query)

for row in cursor.fetchall():
    print('INNER JOIN:',row)

cursor.execute("""
SELECT customers.customer_id,
customers.customer_name,
sales.order_id
FROM customers
INNER JOIN sales
ON customers.customer_name=sales.customer_name""")

result=cursor.fetchall()
columns=[desc[0] for desc in cursor.description]

joined_df=pd.DataFrame(result,columns=columns)
print('AS DATAFRAME:',joined_df)

city_sales=joined_df.groupby('customer_name')['customer_id'].sum()
print('price city wise:',city_sales)

summary=joined_df.groupby('customer_id').agg(
    total_sales=('customer_id','sum'),
    average=('customer_id','mean'),
    order_numbers=('customer_id','nunique')
).reset_index()

print(summary)

summary.to_csv('final_customer_sales_analysis.csv',index=False)

print('final report')

cursor.close()
connection.close()

print('SQL connection closed successfully!')
