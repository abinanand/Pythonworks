from mysql import connector

class Database:
     
     def __init__(self):
        try:
            self.connection = connector.connect(
                host = "localhost",
                user = "root",
                password = "NewPassword123",
                database = "company_db"
            )
            self.cursor = self.connection.cursor()
        except Exception as e:
            print (e)


     def add_employees(self,**kwargs):
        try:
            columns =""
            values =""
            for k,v in kwargs.items():

                columns+=k+","
                values+="%s"+","

            columns = columns.rstrip(",")
            values = values.rstrip(",")
       
            query = f"""
            insert into employees ({columns}) values ({values})
            """
            data = [v for k,v in kwargs.items()]

            self.cursor.execute(query,data)
            self.connection.commit()
            print("record inserted")

        except Exception as e:
            print(e)

     def view_employees(self):
         try:
            query = "select * from employees"
            self.cursor.execute(query)
            records = self.cursor.fetchall()

            for row in records:
                print(row)
         except Exception as e:
            print(e)

     def update_employees(self,emp_id=None,**kwargs):
        
        place_holder =""
        for k,v in kwargs.items():
            place_holder+=k+"="+"%s"+","
        place_holder = place_holder.rstrip(",")

        query = f"update employees set {place_holder} where emp_id = {emp_id}"
        data = [v for k,v in kwargs.items()]

        self.cursor.execute(query,data)
        self.connection.commit()
    


employee_instance = Database()
employee_instance.add_employees(name="Abin",department="DA",salary= 70000)
employee_instance.view_employees()
employee_instance.update_employees(emp_id=1,salary=80000)

         
    