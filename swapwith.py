# swap the values of two variables with using temporary variable
a = int(input("give a value:"))          #10
b = int(input("give b value:"))          #20
temp = a                                 # temp = 10 and a = 10
a = b                                    # a = 20 and b = 20
b = temp                                 # b = 10 and temp = 10
print(f"value of a:{a}")
print(f"value of b:{b}")