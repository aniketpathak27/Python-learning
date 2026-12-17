# 1. Write a program to find the greatest of four numbers entered by the user.

n1 = int(input("Enter number1: "))
n2 = int(input("Enter number2: "))
n3 = int(input("Enter number3: "))
n4 = int(input("Enter number4: "))

if(n1>n2 and n1>n3 and n1>n4):
    print("Greatest no is n1:", n1)

elif(n2>n1 and n2>n3 and n2>n4):
    print("Greatest no is n2:", n2)

elif(n3>n2 and n3>n1 and n3>n4):
    print("Greatest no is n3:", n3)

elif(n4>n2 and n4>n3 and n4>n1):
    print("Greatest no is n4:", n4)