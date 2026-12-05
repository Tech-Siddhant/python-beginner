class Employee: 
    language = "Python" # This is a class attribute
    salary = 1200000


harry = Employee()
harry.language = "JavaScript" # This is an instance attribute
print(harry.language, harry.salary)

# instance attribute is take over class attribute during assignment and retrieval