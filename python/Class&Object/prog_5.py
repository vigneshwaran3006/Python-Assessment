class number:

    def __init__(self):
        self.a = 20
        self.b = 10

    def addition(self):
        self.c = self.a + self.b
        print("Addition Result: ",self.c)


class var(number):
    def subraction(self):
        self.c = self.a - self.b
        print("Subraction Result: ", self.c)

class nobe(var):
    def multiply(self):
        self.c = self.a * self.b
        print("Multiply Result: ", self.c)

out1 = nobe()


out1.addition()
out1.subraction()
out1.multiply()
        


    