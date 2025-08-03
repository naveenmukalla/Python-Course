n = int(input("give n value:"))
factorial = 1
while n>0:
    factorial = factorial*n
    n-=1
print(f"Factorial of number: {factorial}")