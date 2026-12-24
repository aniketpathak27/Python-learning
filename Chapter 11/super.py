class Employee:
    def __init__(self):
        print("constructor of Employee")
    a = 1

class Programmer(Employee):
    def __init__(self):
        print("constructor of Programmer")
    b = 2

class Manager(Programmer): 
    def __init__(self):
        super().__init__()
        print("constructor of Manager")
    c = 3

# v = Employee()
# print(v.a) 

# v = Programmer()
# print(v.a, v.b)

v = Manager()
print(v.a, v.b, v.c)