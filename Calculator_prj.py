"""inputs:
num1
num2
operator

process:
desion making

output:perform operations on inputs"""

num1 = int(input("Enter num1 value: "))
num2 = int(input("Enter num2 value: "))
operator = input("Enter operator: ")
if operator == "+":
    print(f"Addition of two numbers:{num1+num2}")
elif operator == "-":
    print(f"Subtraction of two numbers:{num1-num2}")
elif operator == '*':
    print(f"Multiplication of two numbers:{num1*num2}")
elif operator == "/":
    print(f"Division of two numbers:{num1/num2}")
else:
    print("Invalid operator!")