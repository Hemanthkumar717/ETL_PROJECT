import mysql.connector
import pandas as pd

df = pd.read_csv("orderssrc.csv")


database_name = "E_commerce_project"
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database=database_name
)
cursor = conn.cursor()

insert_query = """INSERT INTO orders_SRC (order_id, customer_id, product_id, quantity, price, 
discount, payment_mode, order_date, shipment_status) values (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""

cursor.executemany(insert_query, df.values.tolist())
conn.commit()
conn.close()

