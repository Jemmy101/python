# 1.	Build a small project combining functions and loops, e.g., Number Analyzer:
# o	Input a number list
# o	Find max, min, sum, average
# o	Count even/odd numbers
# 2.	Exercise: Test all functions locally and push the project to GitHub.

def number_analyzer(numbers):
    maximum = numbers[0]
    minimum = numbers[0]
    total = 0
    even_count =0
    odd_count =0

    for num in numbers:
        if(num>maximum):
            maximum = num
        elif(num<minimum):
            minimum = num
    
        total = total + num

        

        if(num %2 ==0):
            even_count = even_count+1
        else:
            odd_count = odd_count + 1
    average = total / len(numbers)
    
    return maximum , minimum, total, average, even_count,odd_count

user_input = input("Enter the numbers")
numbers = list(map(int, user_input.split()))
maximum , minimum, total, average, even_count, odd_count = number_analyzer(numbers)
print("\n--- Number Analysis ---")
print("Numbers:", numbers)
print("Maximum:", maximum)
print("Minimum:", minimum)
print("Sum:", total)
print("Average:", average)
print("Even count:", even_count)
print("Odd count:", odd_count)
