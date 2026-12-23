class Programmer:
    companny = "Microsoft"
    def __init__(self, name, salary,pin):
        self.name = name
        self.salary =  salary
        self.pin = pin

p = Programmer("Harish", 1200000, 8000023)
print(p.name, p.salary,p.pin,p.companny)
r = Programmer("Rohan", 1200000, 8000023)
print(r.name, r.salary,r.pin,r.companny)