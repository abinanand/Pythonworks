class Rbi:
    def gold_loan_rate(self):
        print("Gold loan rate",8.5)

    def home_loan_rate(self):
        print("Home loan rate",9.2)

    def car_loan_rate(self):
        print("Car loan",8.5)

class HDFC(Rbi):

    def gold_loan_rate(self):
        print("Gold loan rate",9.5)

    def home_loan_rate(self):
        print("Home loan rate",10)

    def car_loan_rate(self):
        print("Car loan",9)

class_instance =HDFC()
class_instance.gold_loan_rate()
class_instance.home_loan_rate()
class_instance.car_loan_rate()
