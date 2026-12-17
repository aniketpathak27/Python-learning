# 1. write a program using functions t find greatest of three numbers

def greatest(a, b, c):
    if (a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c

a = 1
b = 24
c = 3

print(greatest(a, b, c))