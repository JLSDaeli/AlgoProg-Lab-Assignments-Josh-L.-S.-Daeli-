#Multiplication and Division Calculator_Josh L. S. Daeli (2902704983)

numbers = [30, 27, 8, 19, 20, 6]

while True:
    one = int(input("Enter a first number:"))
    if one in numbers:
        print("The first number is valid.") 
        break
    else:
        print("The first number is invalid.")
        print(one)

while True:
    two = int(input("Enter a second number:"))
    if two in numbers:
        print("The second number is valid.")
        break
    else:
        print("The second number is invalid.")
        print(two)

multiplication = one * two
division = one / two


print("The product of the two numbers is", multiplication)
print("The quotient of the two numbers is", division)