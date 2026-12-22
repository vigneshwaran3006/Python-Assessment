'''A Default argument is an argument thay has a predefined value in a function definition.'''
#Example:

def student(name, age=22):  #this is predefined values in parameter 
    print("Name: ",name)
    print("Age: ", age)

student("Vigneshwaran")


#Default value override 
'''def student(name, age=22):  #this is predefined values in parameter 
    print("Name: ",name)
    print("Age: ", age)

student("Vigneshwaran")
student("Bheema", 40)'''

#practice code
#Default Argument
'''def employee(name , salary =25000):
    print("Name:", name)
    print("Salary:", salary)

employee("Vignesh",)
employee("Bheema", 40000)'''
