from python.db_connection import create_connection

connection = create_connection()

cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM customers")

result = cursor.fetchone()

print("Total customers:", result[0])

cursor.close()
connection.close()