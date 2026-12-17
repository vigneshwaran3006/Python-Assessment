def oddeven(num):
    if num % 2 == 0:
        print("Even Number.")
    else:
        print("Odd Number.")

n = int(input("Enter a Number: "))
result = oddeven(n)
print(result)