from mysql import connector

# Step 1 create a connection object
connection = connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
    database = "tripwise_db",
)

# Step 2 create a cursor object
cursor = connection.cursor()

# Step 3 query create
query = """
create table user(
id int primary key auto_increment,
name varchar(200) not null,
email varchar(200) not null unique,
password varchar(200) not null
)

"""
cursor.execute(query)

print("Table created")