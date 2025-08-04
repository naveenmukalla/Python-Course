n = int(input("give n value:"))
factorial = 1
while n>0:
    factorial = factorial*n
    n-=1
print(f"Factorial of number: {factorial}")


n =int(input("enter n value:"))
factorial=1
for i in range(1,n+1):
    factorial *=i
print(f"factorial of 5 is {factorial}")