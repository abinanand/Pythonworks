from mysql import connector

connection = connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
    database = "empy_db",
)
cursor = connection.cursor()

query = """
CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(100),
    salary INT
)
"""

cursor.execute(query)
connection.commit()
print("Table created successfully")
