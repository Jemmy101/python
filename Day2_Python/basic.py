def user_intro():
    name = input("Enter your name")
    age = int(input ("Enter your age"))
    country = input("Enter your country name")

    print(f"Hello, I am {name}, I am {age} years old, and I am from {country}.")

def calculator():
    choice = int(input("Enter the choice 1.SUM, 2. Difference, 3. Product, 4.Division"))
    first_number = int(input("Enter first number"))
    second_number = int(input("Enter second_number"))

    if(choice == 1):
        sum = first_number + second_number
        print(f"The sum of two numbers is {sum}")
    elif(choice == 2):
        diff = first_number - second_number
        print(f"The difference between two numbers are {diff}")
    elif(choice ==3):
        prod = first_number * second_number
        print(f"The product of numbers are {prod}")
    elif(choice == 4):
        div = first_number/second_number
        print("The division of two numbers are {div}")
    else:
        print("Error")

def area():
    length = int(input("Enter the length of a rectangle"))
    width = int(input("Enter the width of a rectangle"))

    area= length * width
    print (f"The area of rectangle is {area}")

def convertor():
    fahrenheit = int(input("Enter the Fahrenheit"))
    celsius =(fahrenheit - 32) * 5/9

    print(f"After converting into celsius, the value is {celsius}")

def checker():
    first_number = int(input("Enter the first number"))
    second_number = int(input("Enter the second number"))
    third_number = int(input("Enter the third number"))

    if(first_number> second_number and first_number> third_number):
        print(f"{first_number} is the greatest number")
    elif(second_number> first_number and second_number > third_number):
        print(f"{second_number} is the greatest number")
    elif(third_number>first_number and third_number> second_number):
        print(f"{third_number} is the greatest number")
    else:
        print("There may be two number which is equal")

while True:
    choice = int(input("Enter your choice 1. User Intro 2. Calculator 3. Area of Rectangle 4. F to C Converter 5. Largest Number Checker 6. Exit"))

    if (choice == 1):
        user_intro()

    elif(choice == 2):
        calculator()

    elif(choice == 3):
        area()
    elif(choice == 4):
        convertor()
    elif(choice ==5):
        checker()
    elif(choice == 6):
        break
    else:
        print("Invalid input")