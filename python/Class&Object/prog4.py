class student:
    def data(self):
        self.name = input("Enter a Name: ")
        self.rollno = int(input("Enter a Roll No: "))
        self.tamil = int(input("Tamil: "))
        self.english = int(input("English: "))
        self.maths = int(input("Maths: "))
        self.science = int(input("Science: "))
        self.social_science = int(input("Social science: "))

    def calculation(self):
        self.total = (self.tamil + self.english + self.maths + self.science + self.social_science )
        self.average = (self.total / 5)
        print("Total: ",self.total)
        print("Average: " ,self.average)

d1=student()

d1.data()
d1.calculation()

print("its my own code")

