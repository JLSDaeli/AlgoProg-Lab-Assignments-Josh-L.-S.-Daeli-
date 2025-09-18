#Simple Arithmetic Expressions_Josh L. S. Daeli (2902704983)

numbers = [5, 90, 78, 12, 43, 2, 9, 16]

while True:
    one = int(input("Enter a first number: "))
    if one in numbers:
        print("The first number is valid.")
        break
    else:
        print("The first number is invalid")

while True:
    two = int(input("Enter a second number: "))
    if two in numbers:
        print("The second number is valid.")
        break
    else:
        print("The second number is invalid")

while True:
    three = int(input("Enter a third number: "))
    if three in numbers:
        print("The third number is valid.")
        break
    else:
        print("The third number is invalid")

answer = (one + two) * three

print("The answer of the equation is", answer)