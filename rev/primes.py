m = (int(input("print primes till ->")))

for num in range (2,m):
    mark = 0

    for i in range(2,num):
        if num % i == 0:
            mark =1
            break

    if mark == 0:
        print(num)