import mysql.connector

database_name = "E_commerce_project"
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database=database_name
)
cursor = conn.cursor()

# transformation logic
# total_amount = (quantity * price) - discount

insert_query = """INSERT INTO orders_TGT (order_id, customer_id, product_id, total_amount, order_date)
select order_id, customer_id, product_id, (quantity * price) - discount as total_amount, order_date from orders_SRC"""
cursor.execute(insert_query)
conn.commit()
cursor.close()
conn.close()
