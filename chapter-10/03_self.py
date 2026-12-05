class Employee: 
    language = "Python" # This is a class attribute
    salary = 1200000
    

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod # here we just want a function which is just greeting function and 
    # we don't want to take self as parameter in this function so we can use static method
    def greet():
        print("Good morning")


siddhant = Employee()
# siddhant.language = "JavaScript" # This is an instance attribute
siddhant.greet()
siddhant.getInfo() 
# another way - Employee.getInfo(siddhant)

# so if we are not taking self in getInfo function then we can call it like Employee.getInfo(siddhant) 
# but if we are taking self in getInfo function then we can call it like siddhant.getInfo()