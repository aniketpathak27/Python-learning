# write a program to convert C into Ferenheit using fucntions

# c/5 = (f - 32)/9
# c = 5*(f-32)/9

def convert(f):
    return 5*(f-32)/9
    

f = int(input("Enter Temperature in F: "))
c = convert(f)
print(f"{round(c,2)}°C")