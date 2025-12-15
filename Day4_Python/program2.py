# Write a function to check if a string is a palindrome
def pal(str):
    return str == str[::-1]
   

str = input("Enter a string")
if pal(str):
    print("The string is palindrome")
else:
    print("The string is not palindrome")
