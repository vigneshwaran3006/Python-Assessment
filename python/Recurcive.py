
# Recursive Function
# A function calls itself.

def function1(number):

    if number == 1:
        return 1

    else:
        result = number * function1(number - 1)
        return result


output = function1(5)
print(output)
