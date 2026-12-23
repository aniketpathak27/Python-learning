class Demo:
    a = 4

o = Demo()
print(o.a) #prints class attribute bcz instance attribute is not [present]
o.a = 0 # instance attribute is set

print(o.a) # prints the instance attribute because instance is present now

print(Demo.a) # prints the class attribute