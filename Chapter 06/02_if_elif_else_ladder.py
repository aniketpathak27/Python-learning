a = int(input("Enter your age:"))

# if elif else ladder
if(a>=18):
    print("you are above the age of consent")
    print("Good for you")

elif(a<0):
    print("Yo are entering an invalid age")

elif(a==0):
    print("You have entered 0 which is not a valid age")

else:
    print("you are below the age of consent")

print("End of program")