from mysql import connector

connection = connector.connect(
    host="localhost",
    user="root",
    password="NewPassword123",
    database="py_db"
)

print("connection success")