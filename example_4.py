# taking multiple inputs in a single line
a = input()
x,y,z = a.split(" ")
sum = int(x)+int(y)+int(z)
print("Sum of Inputs:",sum,sep="")