class Employee:
    language = "Python" #This is a class attribute
    salary = 1000000

mangru = Employee()
mangru.language = "C++" #This is an instance attribute and instance > class at preference in set or get 
print(mangru.language, mangru.salary) 
