"""5. Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats) and get
fare information of train running under Indian Railways."""

from random import randint

class Train:
    
    def __init__(self, TrainNo):
        self.TrainNo = TrainNo

    def book(self, fro, to):
        print (f"the ticker is booked in train no: {self.TrainNo} from {fro} to {to}")

    def get_status(self):
        print (f"train no {self.TrainNo} is running on time")

    def get_fare(self, fro, to):
        print (f"ticket fare in train no: {self.TrainNo} from {fro} to {to} is {randint (222, 5555)}")

t = Train(12389)
t.book ("pune", "rewa")
t.get_status()
t.get_fare("pune", "rewa")
