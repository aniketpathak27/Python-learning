class Employee:
    language = "Python"
    salary = 1800000

    def getInfo(self):
        print(f"The language is {self.language}, the salary is {self.salary}")


nina = Employee()
nina.language = "JavaScript"
nina.getInfo()
# Employee.getInfo(nina)
# line 11 and 12 is same

# 'self' refers to instance of a class . it automatically passes with function call form an object