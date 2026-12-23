class Employee:
    language = "Python"
    salary = 1800000

    def __init__(self,name, salary, language): # dunder method it is automatically called starts with __xyz__
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}, the salary is {self.salary}")

    @staticmethod #decoratormark  kar diya ye object property nhe lega
    def greet():
        print("Hello Ji")


nina = Employee("Nina", 1500000, "JavaScirpt")
# nina.name = "Nina"
print(nina.name, nina.salary, nina.language)
# __init__ call ho jayega agar naya object banau toh
# aniket = Employee()