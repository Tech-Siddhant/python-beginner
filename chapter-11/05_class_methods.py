class Employee:
    a = 1
    
    @classmethod # this is a class method which takes class as first argument and not the instance attribute
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

e = Employee()
e.a = 45

e.show()