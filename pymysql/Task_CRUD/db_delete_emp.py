from mysql import connector

connection = connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
    database = "empy_db",
)
cursor = connection.cursor()

delete_query = "DELETE FROM employees WHERE id = %s"
cursor.execute(delete_query, (2,))
connection.commit()
print("Record deleted successfully")

cursor.close()
connection.close()
print("Connection closed")
