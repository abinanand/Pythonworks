from mysql import connector

connection = connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
    database = "empy_db",
)
cursor = connection.cursor()

update_query = """
UPDATE employees SET salary = %s WHERE id = %s
"""

cursor.execute(update_query, (70000, 1))
connection.commit()
print("Record updated successfully")
