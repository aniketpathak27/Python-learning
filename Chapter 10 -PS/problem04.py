class Calculator:
    def __init__(self,n):
        self.n = n

    def square(self):
        print(f"The square is {self.n*self.n}")

    def cube(self):
        print(f"Thecube is {self.n*self.n*self.n}")

    def squareroot(self):
        print(f"Thecube is {self.n**1/2}")

    @staticmethod
    def hello():
        print("hello ji kya haal ye lo twada result")
    

a = Calculator(4)
a.hello()
a.square()
a.cube()
a.squareroot()