import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vipin@55",
    database="bankdb"
)

print("✅ Database Connected Successfully")