import mysql.connector

database_name = "E_commerce_project"
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database=database_name
)
cursor = conn.cursor()

# validation logic
# count
 
countsrc="SELECT COUNT(*) FROM orders_SRC"
cursor.execute(countsrc)
result = cursor.fetchone()
print("Total number of records in orders_SRC:", result[0])

counttgt="SELECT COUNT(*) FROM orders_TGT"
cursor.execute(counttgt)
result = cursor.fetchone()
print("Total number of records in orders_TGT:", result[0])

#Null values check
nulltgt="SELECT * FROM orders_TGT WHERE order_id IS NULL"
cursor.execute(nulltgt)
result = cursor.fetchall()
print("Records with NULL order_id in orders_TGT:", len(result))

#duplicate records check
duplicatetgt="SELECT order_id, COUNT(*) FROM orders_TGT GROUP BY order_id HAVING COUNT(*) > 1"
cursor.execute(duplicatetgt)
result = cursor.fetchall()
print("Duplicate records in orders_TGT:", len(result))

#aggregate check
aggregatetgt="SELECT SUM(total_amount) FROM orders_TGT"
cursor.execute(aggregatetgt)
result = cursor.fetchone()
print("Total amount in orders_TGT:", result[0])

cursor.close()
conn.close()



