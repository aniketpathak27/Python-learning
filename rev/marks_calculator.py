print("Enter the marks for 5 subjects:")

marks= []

for i in range(5):
    n=int(input(f"subject{i+1} :"))
    marks.append(n)

print(f"Total ={sum(marks)}")
print(f"Average ={sum(marks)/5}")