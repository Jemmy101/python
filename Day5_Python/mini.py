import function

number = int(input("Enter a number"))
str = input("Enter a string")
if (function.prime(number) <=2):
    print(f"The number {number} is prime number")
else:
    print(f"The number {number} is composite number")

print(f"The factorial of {number} is {function.fact(number)}")

print(f"The reverse of {str} is {function.reverse(str)}")

print(f"The number of vowel in {str} is {function.vowels(str)}")