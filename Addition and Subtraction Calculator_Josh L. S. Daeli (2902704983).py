#Addition and Subtraction Calculator_Josh L. S. Daeli (2902704983)

numbers = [29, 27, 9, 7, 41, 80]

while True:
    one = int(input("Enter a first number:"))
    if one in numbers:
        print("The first number is valid.")
        break
    else:
        print("The first number is invalid.")

while True:
    two = int(input("Enter a second number:"))
    if two in numbers:
        print("The second number is valid.")
        break
    else:
        print("The second number is invalid.")

addition = one + two
subtraction = one - two


print("The sum of the two numbers is", addition)
print("The difference of the two numbers is", subtraction)