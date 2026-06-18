# transformation logic
# total_amount = (quantity * price) - discount


import mysql.connector



database_name = "E_commerce_project"
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database=database_name
)
cursor = conn.cursor()

create_table_query = """
CREATE TABLE IF NOT EXISTS orders_TGT ( order_id INT,
    customer_id INT,
    product_id INT,
    total_amount decimal(10, 2),
    order_date DATE
)"""
cursor.execute(create_table_query)

cursor.close()
conn.close()




