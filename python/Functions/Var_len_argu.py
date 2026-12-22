'''Variable lenth arguments allows a function to accept any number of positional arguments.'''

#Variable length arguments...
def students(*name):
    print(name)
students("Vignesh","Bheema","Divya")



def add(*numbers):
    total = 0

    for num in numbers:
        total = total + num

    print("Total", total)

add(10,20,30,40,50)