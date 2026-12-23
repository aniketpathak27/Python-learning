class Employee:
    a = 1

class Programmer(Employee):
    b = 2

class Manager(Programmer):
    c = 3

v = Employee()
print(v.a) # Prints the a attribute
# print(v.b) # shows an error as there is no  attribute in Employee class

v = Programmer()
print(v.a, v.b)

v = Manager()
print(v.a, v.b, v.c)