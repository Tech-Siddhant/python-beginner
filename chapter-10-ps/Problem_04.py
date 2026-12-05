"""Add a static method in problem 2, to greet the user with hello."""

class calculator:
    def __init__ (self, n):
        self.n = n
    def square(self):
        print (f"the square is {self.n*self.n}")
    def cube(self):
        print (f"the cube is {self.n*self.n*self.n}")
    def squareroot(self):
        print (f"the square root is {self.n**(1/2)}")

    @staticmethod
    def hello():
        print("Hello, welcome to the calculator!")

a = calculator(5)
a.hello() # Calling the static method to greet the user
a.square()
a.cube()
a.squareroot()