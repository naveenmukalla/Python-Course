a=10 # a = 1010
b=12 # b = 1100
#here output is '1' when all inputs is '1' otherwise '0' for bitwise and
c = a&b
print(c)
#here output is '1' when atleast one input is '1' otherwise '0' for bitwise or
c = a|b
print(c)
#here output is '1' when only one input is '1' otherwise '0' for bitwise xor
c = a^b
print(c)
# inverts the bits changing 1 to 0 and 0 to 1 (a = ~n) where ~n = -(n+1)
c = ~a 
print(c)
c = ~b
print(c)
# b = 1100  it shifts 2bits to left then it becomes 110000
c = a<<2
print(c)
# b = 1010 it shifts 2 bits to right then it becomes 0011
c = b>>2
print(c)