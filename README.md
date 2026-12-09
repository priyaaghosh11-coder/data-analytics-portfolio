SQL + Python Integration Project

Project Overview

This project demonstrates how to integrate MySQL with Python to retrieve, process, analyse, and export business data.

The project combines SQL queries with Python libraries to perform data analysis and generate customer sales reports.

Objectives

- Connect Python to a MySQL database.
- Execute SQL queries directly from Python.
- Retrieve records using SQL cursors.
- Convert SQL query results into Pandas DataFrames.
- Perform data cleaning and filtering.
- Use SQL aggregation and JOIN operations.
- Analyse customer sales and revenue.
- Export analytical results into CSV files.

Technologies Used

- Python
- MySQL
- MySQL Connector/Python
- Pandas
- VS Code

Key Concepts Covered

Concept| Application
MySQL Connection| Connecting Python to MySQL
SQL SELECT| Retrieving records
Fetchone() and Fetchall()| Retrieving query results
Pandas DataFrame| Structuring SQL results
Data Cleaning| Handling missing and duplicate values
GROUP BY| Grouping customer records
Aggregate Functions| Calculating totals and averages
INNER JOIN| Combining customer and sales tables
ORDER BY| Sorting analytical results
CSV Export| Saving final reports

Project Workflow

1. Establish a connection between Python and MySQL.
2. Retrieve database tables and records.
3. Convert SQL results into Pandas DataFrames.
4. Perform data cleaning and exploratory checks.
5. Execute aggregation queries.
6. Join customer and sales data.
7. Calculate customer-wise sales performance.
8. Export the final analysis into CSV files.

Example SQL Analysis

SELECT
    customer_name,
    SUM(price * quantity) AS total_sales
FROM sales
GROUP BY customer_name
ORDER BY total_sales DESC;

Note: This example assumes the sales table contains customer_name, price, and quantity columns.

Output Files

- "sql_analysis.csv"
- "customer_sales_report.csv"
- "final_customer_sales_analysis.csv"

Installation

Install the required Python libraries:

pip install mysql-connector-python pandas

Learning Outcomes

Through this project, I gained practical experience in:

- Connecting relational databases with Python.
- Executing SQL queries programmatically.
- Working with structured datasets using Pandas.
- Combining SQL and Python for business analytics.
- Generating customer-level sales reports.
- Exporting analytical results for further use.

Author

Priya Ghosh

Business Analytics | SQL | Python | Power BI