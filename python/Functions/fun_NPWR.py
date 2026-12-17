def oddeven():
    num = int(input("Enter a Number: "))
    if num % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"

result = oddeven()
print(result)
