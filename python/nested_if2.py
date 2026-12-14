gender = input("Enter Your gender:")
if gender == "male":
    print("You select the Job.")
else:
    print("You are not select the job. ")

age = int(input("Enter your age:"))
if age >= 18:
    print("perfect age mathing.")
else:
    print("age is not matching.")

qualification = input("enter your qualification:")
if qualification == "BECSE" or qualification == "BSC":
    print("your qualification is matched.")
else:
    print("Your qualification is not match.")
