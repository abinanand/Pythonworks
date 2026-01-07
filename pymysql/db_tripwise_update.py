from mysql import connector
connection = connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
    database = "tripwise_db"
)

cursor = connection.cursor()

query = "update user set name = %s, password = %s where id = %s"
data = ("aadhil","aadhil@123",1)
cursor.execute(query,data)
connection.commit()

print("Record updated")
