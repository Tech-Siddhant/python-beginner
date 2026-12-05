class Employee: 
    language = "Python" 
    salary = 1200000

    def __init__(self, name, language, salary): # this is dunder method which is called automatically
        # it starts with double underscore and ends with double underscore
        self.name = name
        self.language = language
        self.salary = salary
        print ("i am iron man")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")

siddhant = Employee("siddhant", "golang", 1200000)
# if i want to call like this then i have to pass self, language and salary as parameters in __init__ method 
print(siddhant.name)
print (siddhant.language)

siddhant.getInfo()
siddhant.greet() # this is static method so we can call it without creating
