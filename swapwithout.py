# swap the values of two variables without using temporary variable
a = int(input("give a value:"))          #10
b = int(input("give b value:"))          #20
a = a + b                                # a = 10 + 20 = 30
b = a - b                                # b = 30 - 20 = 10
a = a - b                                # a = 30 - 10 = 20
print(f"value of a:{a}")
print(f"value of b:{b}")