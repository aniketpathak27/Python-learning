class Employee:
    language = "Py"
    salary = 1000000

aniket = Employee()
print(aniket.language, aniket.salary)

rohan = Employee()
print(rohan.salary, rohan.language)


class Student:
    def __init__(self,name,roll):
        self.name = name
        self.roll = roll

    def display(self):
        print("Name", self.name)
        print("Roll", self.roll)

s1 = Student("Modi", 101)
s2 = Student("Rahul", 102)
s3 = Student("Kejriwal", 103)
s4 = Student("didi", 104)
s5 = Student("Shah", 105)


s1.display()
s2.display()
s3.display()
s4.display()
s5.display()
