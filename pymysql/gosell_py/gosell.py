from mysql import connector

class vehicles:

    def __init__(self):
        try:
            self.connection = connector.connect(
                host = "localhost",
                user = "root",
                password = "NewPassword123",
                database = "gosell_db"
            )

            self.cursor = self.connection.cursor()

            print("db connection ok.....")

        except Exception as e:
            print(e)

    def add_vehicle(self,**kwargs):

        try:
            columns =""
            values =""
            for k,v in kwargs.items():

                columns+=k+","
                values+="%s"+","

            columns = columns.rstrip(",")
            values = values.rstrip(",")
       
            query = f"""
            insert into vehicle ({columns}) values ({values})
            """
            data = [v for k,v in kwargs.items()]

            self.cursor.execute(query,data)
            self.connection.commit()
            print("record inserted")

        except Exception as e:
            print(e)

    def list_vehicles(self):
        try:
            query = "select*from vehicle"
            self.cursor.execute(query)
            records = self.cursor.fetchall()

            for row in records:
                print(row)
        except Exception as e:
            print(e)

    def retrive_vehicle(self,id=None):
        try:
            query = "select*from vehicle where id=%s"
            data =(id,)
            self.cursor.execute(query,data)
            records = self.cursor.fetchone()
            print(records)

        except Exception as e:
            print(e)

    def delete_vehicle(self,id=None):
        try:
            query = "delete from vehicle where id =%s"
            data = (id,)
            self.cursor.execute(query,data)
            self.connection.commit()
            print("Record deleted")

        except Exception as e:
            print(e)

    def update_vehicle(self,id=None,**kwargs):
        
        place_holder =""
        for k,v in kwargs.items():
            place_holder+=k+"="+"%s"+","
        place_holder = place_holder.rstrip(",")

        query = f"update vehicle set {place_holder} where id = {id}"
        data = [v for k,v in kwargs.items()]

        self.cursor.execute(query,data)
        self.connection.commit()
            

vehicle_instance = vehicles()
#vehicle_instance.add_vehicle(name="Maruti Baleno",price=650000,year=2020,fuel_type="petrol",comments="Well maintained",running_km=49000,owner_type="single",owner="Satheesh Kumar",location="Vellore")
#vehicle_instance.list_vehicles()
vehicle_instance.retrive_vehicle(id=7)
#vehicle_instance.delete_vehicle(id=8)
vehicle_instance.update_vehicle(id=7,price=720000,fuel_type ="petrol")