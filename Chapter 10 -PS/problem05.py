from random import randint

class Train:

    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is booked in Train no: {self.trainNo} from {fro} to {to}")

    def getStaus(self, fro, to):
        print(f"Train no:{self.trainNo} form {fro} to {to} is Running on time ")

    def getFare(self, fro, to):
        print(f"Ticket fare in Train no: {self.trainNo} from {fro} to {to} is {randint(200, 5555)}")


t = Train(12305)
t.book("Howrah", "New Delhi")
t.getStaus("Howrah", "New Delhi")
t.getFare("Howrah", "New Delhi")