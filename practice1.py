#class Student:
#    print("====Student Class====")

#    def __init__(self, name, roll_no, branch):
#        self.name = name
#        self.roll_no = roll_no
#        self.branch = branch

#    def study(self):
#        print(self.name, "is studying")



#Student1 = Student("sanvee", "123", "CSE")
#print(Student1.name)
#print(Student1.roll_no)
#print(Student1.branch)
#Student1.study()

#Student2 = Student("Surya" , "456", "CSE")
#Student2.study()


#class Student:

#   def __init__(self, name):
#        self.name = name
#        self.__marks = 90


#student = Student("Krishna")
#print(student.name)
#print(student._Student.__marks)

class ATM:
    def withdraw(self):
        self.__check_pin()
        self.__check_balance()
        self.__dispense_cash()
        print("cash withdrawn successfully")

    def __check_pin(self):
        print("Checking PIN successfully...")

    def __check_balance(self):
        print("Checking account balance...")

    def __dispense_cash(self):
        print("Dispensing cash successfully...")

atm = ATM()
atm.withdraw()




class Car:

    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

    def drive(self):
        print(self.brand, "is running on the road.")

car1 = Car("Toyota", "Fortuner", "Black")
car2 = Car("Hyundai", "Creta", "White")

print(car1.brand)
print(car1.model)
print(car1.color)
car1.drive()

print(car2.brand, car2.model, car2.color)
car2.drive()
