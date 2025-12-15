# Exercises (push all to GitHub):
# 1.	Function to check if a number is prime
# 2.	Function to calculate factorial
# 3.	Function to reverse a string
# 4.	Function to count vowels in a string

def prime(number):
    count = 0
    for i in range(1, number+1):
        if(number%i==0):
            count = count +1
    return count
    

def fact(number):
    fact = 1
    for i in range(1, number+1):
        fact = fact * i
    return fact

def reverse(str):
    rev = str[::-1]
    return rev

def vowels(str):
    vowels = "aeiouAEIOU"
    vowel_count =0
    for char in str:
        if char in vowels:
            vowel_count = vowel_count +1
    
    return vowel_count


