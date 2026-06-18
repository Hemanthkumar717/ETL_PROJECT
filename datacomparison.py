import mysql.connector
import pandas as pd


database_name = "E_commerce_project"
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database=database_name
)
cursor = conn.cursor()

#data comparison logic
datacomparison_totalamount = """select s.customer_id,s.product_id, ((s.quantity * s.price) - s.discount) as total_src, t.total_amount
from orders_src s join orders_tgt t on s.order_id=t.order_id;"""
cursor.execute(datacomparison_totalamount)
result = cursor.fetchall()

df = pd.DataFrame(result, columns=['customer_id', 'product_id', 'total_src', 'total_tgt'])
print(df)
cursor.close()
conn.close()

