"""n = int(input("enter a number:"))
fact = 1
for i in range(1,n+1):
    fact*=i
    print(fact)"""

"""n=int(input("enter a number"))
if n<2:
    print("neither prime not composite")
else:
  for i in range(1,n+1):
    if n%i==0:
        print("It is a composite number")
        break
    else:
        print("prime number")"""

"""n = int(input("enter a number:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*",end=" ")
    print()"""

'''n = int(input("enter a number:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()'''

'''n = int(input("enter a number:"))
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()'''
''''n = int(input("enter a number:"))
for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end=" ")
    for k in range(1,2*i):
        print("*",end=" ")
    print()'''

'''n=input("enter password:")
uc=0
lc=0
num=0
sp=0
for i in n:
    if i.isupper():
        uc=1
    elif i.islower():
        ic=1
    elif i.isdigit():
        num=1
    else:
        sp=1
if len(n)>=8 and uc==1 and lc==1 and num==1 and sp==1:
    print("strong password")
else:
    print("week password")88'''


'''class Car:
    wheels=4
    def __init__(self):
        self.modal="BMW"
        self.mil=15
    def display(self):
        return (self.model ,self.mil)
c1=Car()
c2=Car()
c1.wheels=3
print(c2.wheels)
print(c1.wheels)
print(Car.wheels)

class ComplexNumber:
    def __init__(self,r,i):
        self.real=r
        self.imaginary=i
        def __add__(self,other):
            return f"(self.real+other.real)+(self.imaginary+otherimaginary)i"
        c1=ComplexNumber(1,2)
        c2=ComplexNumber(3,4)
        print(c1+c2)'''