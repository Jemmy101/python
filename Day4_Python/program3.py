#Use a loop to print all even numbers between 1–50.

def even(n):
    for i in range (1, n+1):
        if(i%2==0):
            print (i)

n = int(input("Enter a number"))
print(even(n))