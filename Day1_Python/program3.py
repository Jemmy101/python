# Swap Two Numbers
# Use a temporary variable
# Use Python trick: a, b = b, a

print("Swapping two numbers")
first_number= int(input("Enter the first number"))
second_number = int(input("Enter the second number"))
print(f"Before swapping the value of first number is {first_number} and second number is {second_number}")
(first_number,second_number) = (second_number,first_number)
print(f"After swapping the value of first number is {first_number} and second number is {second_number}")