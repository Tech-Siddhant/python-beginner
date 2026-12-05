class Employee:
    a = 1
    
    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

    @property 
    def name(self):
        return f"{self.fname} {self.lname}"
    
    @name.setter
    def name (self,value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]

e = Employee()
e.a = 45

e.name = "Harry Khan"
print(e.fname, e.lname)

e.show()

# in this code we have used property decorator to create a property name which is a combination of first name and last name. 
# We have also used setter decorator to set the value of first name and last name using the property name.
# here encapsulation is used to hide the implementation details of the class and provide a simple interface to the user.
# abstraction is used to hide the implementation details of the class and provide a simple interface to the user.