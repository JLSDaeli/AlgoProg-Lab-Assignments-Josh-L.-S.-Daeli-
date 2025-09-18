#Number Comparison_Josh L. S. Daeli (2902704983)

numbers = [9, 10, 3, 78, 100, 39]

while True:
    one_num = int(input("Enter a first number: "))
    if one_num in numbers:
        print("The first number is valid")
        break
    else:
        print("The first number is invalid")

while True:
    two_num = int(input("Enter a second number: "))
    if two_num in numbers:
        print("The second number is valid")
        break
    else:
        print("The second number is invalid")

while one_num >= two_num:
    print("True")
    exit()
else:
    print("False")