import pandas as pd
import sqlite3

with sqlite3.connect("../db/lesson.db") as conn:
    sql_statement = """SELECT 
        line_items.line_item_id,
        line_items.quantity,
        products.product_id,
        products.product_name,
        products.price
    FROM line_items
    JOIN products
    ON line_items.product_id = products.product_id
"""

df = pd.read_sql_query(sql_statement, conn)
print(df.head())

# Add a column to the DataFrame called "total". This is the quantity times the price. 
# (df['total'] = df['quantity'] * df['price'].) Print out the first 5 lines of the DataFrame to make sure this works.
df['total'] = df['quantity'] * df['price']
print(df.head())

#Add groupby() code to group by the product_id. Use an agg() method that specifies 'count' for the line_item_id column, 
#'sum' for the total column, and 'first' for the 'product_name'. Print out the first 5 lines of the resulting DataFrame. 
# Run the program to see if it is correct so far.

result = df.groupby('product_id').agg({'line_item_id': 'count', 'total': 'sum', 'product_name': 'first'})
print(result.head())

#Sort the DataFrame by the product_name column.
result.sort_values(by='product_name',ascending=False,inplace=True)
print(result.head)

#Add code to write this DataFrame to a file order_summary.csv, which should be written in the assignment9 directory. 
# Verify that this file is correct.
import csv

result.to_csv("order_summary.csv", index=True)
