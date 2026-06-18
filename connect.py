import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root")

create_db = "CREATE DATABASE IF NOT EXISTS E_commerce_project"
cursor = conn.cursor()
cursor.execute(create_db)
print("Database created successfully")
 


