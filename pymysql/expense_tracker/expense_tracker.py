from mysql import connector

class expense_tracker:

    def __init__(self):
        try:
            self.connection = connector.connect(
                host = "localhost",
                user = "root",
                password = "NewPassword123",
                database = "expense_db"     
            )
            self.cursor = self.connection.cursor()
            print("Mysql Connection successful")

        except Exception as e:
            print(e)

    def add_expense(self,**kwargs):
        try:
            columns =""
            values =""
            for k,v in kwargs.items():
                columns+=k+","
                values+="%s"+","
            
            columns = columns.rstrip(",")
            values = values.rstrip(",")

            query = f"""
            insert into expense_track({columns}) values({values})
            """
            data = [v for k,v in kwargs.items()]

            self.cursor.execute(query,data)
            self.connection.commit()
            print("record inserted")
        except Exception as e:
            print(e)

    def view_expense(self):
        try:
            query = "select * from expense_track"
            self.cursor.execute(query)
            records = self.cursor.fetchall()

            for row in records:
                print(row)
        except Exception as e:
            print(e)

    def update_expense(self,expense_id,amount):
        try:

            query = """
            update expense_track set amount = %s where expense_id = %s
            """
            self.cursor.execute(query,(amount,expense_id))
            self.connection.commit()
        except Exception as e:
            print(e)

    def delete_expense(self,expense_id):
        try:
            query = "delete from expense_track where expense_id = %s"
            self.cursor.execute(query,(expense_id,))
            self.connection.commit()
        except Exception as e:
            print(e)  

            
    
expense_instance = expense_tracker()
expense_instance.add_expense(title = "Groceries",amount = 1200,category = "Food",expense_date = "2026-01-05")
expense_instance.view_expense()
expense_instance.update_expense(1,1500)
expense_instance.delete_expense(2)


