class Employee:
    company = "ITC"
    name = "Default Name"
    def show(self):
        print(f"The name is {self.name} and the Company is {self.company}")


class Coder:
    language = "Python"
    def printLanguages(self):
        print(f"Out of all of the languages here is your language: {self.language}")

class Programmer(Employee, Coder):
    company = "ITC Infotech"
    def showLanguage(self):
        print(f"The name is {self.company} and he/she is good with {self.language}")


a = Employee()
b = Programmer()

b.show()
b.showLanguage()
b.printLanguages()