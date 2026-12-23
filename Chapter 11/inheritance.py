class Employee:
    company = "ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")


# class Programmer:
#     company = "ITC Infotech"
#     def shoe(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")

#     def showLanguage(self):
#         print(f"The name is {self.name} and he/she is good with {self.language}")

class Programmer(Employee):
    company = "ITC Infotech"
    def showLanguage(self):
        print(f"The name is {self.name} and he/she is good with {self.language}")


a = Employee()
b = Programmer()

print(a.company, b.company)