from random import randint

class Train:

    def __init__(slf, trainNo):
        slf.trainNo = trainNo

    def book(slf, fro, to):
        print(f"Ticket is booked in Train no: {slf.trainNo} from {fro} to {to}")

    def getStaus(slf, fro, to):
        print(f"Train no:{slf.trainNo} form {fro} to {to} is Running on time ")

    def getFare(slf, fro, to):
        print(f"Ticket fare in Train no: {slf.trainNo} from {fro} to {to} is {randint(200, 5555)}")


t = Train(12305)
t.book("Howrah", "New Delhi")
t.getStaus("Howrah", "New Delhi")
t.getFare("Howrah", "New Delhi")