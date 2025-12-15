# Loops & Conditions (Easy Problems)
# Print numbers 1–50
# Print all even numbers between 1–50
# FizzBuzz from 1–20 (If divisible by 3 → “Fizz”, by 5 → “Buzz”, both → “FizzBuzz”)

print("Printing number from 1 to 50")
n=51
for i in range(n) :
    print(i)
print("Printing all even number between 1-50")
n=51
for i in range(n):
    if(i%2 ==0):
        print(i)

print("FizzBuzz from 1–20 (If divisible by 3 → “Fizz”, by 5 → “Buzz”, both → “FizzBuzz”)")
number = 20
for i in range(number):

    if(i%3==0 and i%5==0):
        print("FIZBUZ")
    elif(i%5==0):
        print("BUZ")
    elif(i%3==0 ):
        print("FIZ")