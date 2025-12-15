# Max of Three Numbers
# Using if-else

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
  