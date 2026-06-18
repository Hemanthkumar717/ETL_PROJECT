import mysql.connector

database_name = "E_commerce_project"
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database=database_name
)
cursor = conn.cursor()

create_table_query = """CREATE TABLE IF NOT EXISTS orders_SRC (
order_id INT PRIMARY KEY,
customer_id INT,
product_id INT,
quantity INT,
price DECIMAL(10, 2),
discount DECIMAL(10, 2),
payment_mode VARCHAR(50),
order_date DATE,
shipment_status VARCHAR(50)
)"""

cursor.execute(create_table_query)

conn.close()