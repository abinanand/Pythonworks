from mysql import connector
connection = connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
    database = "tripwise_db",
)

cursor = connection.cursor()

query = """

insert into user (name,email,password) values(%s,%s,%s)

"""
data =[
     ("shafi","shafi@gmail.com","shafi@123"),
     ("resin","resin@gmail.com","resin@123"),
     ("lijo","lijo@gmail.com","lijo@123")

]
cursor.executemany(query,data)
connection.commit()
print("Query executed.....")   

cursor.close()
connection.close()

