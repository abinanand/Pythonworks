from mysql import connector

connection = connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
    database = "empy_db",
)
cursor = connection.cursor()

select_query = "SELECT * FROM employees"
cursor.execute(select_query)

results = cursor.fetchall()

for row in results:
    print(row)
