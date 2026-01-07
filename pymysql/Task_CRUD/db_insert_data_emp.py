from mysql import connector

connection = connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
    database = "empy_db",
)
cursor = connection.cursor()

insert_query = """
INSERT INTO employees (name, department, salary)
VALUES (%s, %s, %s)
"""

data = [
    ("Abin", "IT", 60000),
    ("Anand", "HR", 45000),
    ("Rahul", "Finance", 55000)
]

cursor.executemany(insert_query, data)
connection.commit()
print("Records inserted successfully")
