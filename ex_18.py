a = int(input("Give a:"))   
b = int(input("Give b:"))
c = int(input("Give c:"))
d = (b**2)-4*a*c
root1 = (-b+(d**(0.5)))/2*a
root2 = (-b-(d**(0.5)))/2*a
if root1 == root2:
    print("roots are equal")
else:
    print("roots are not equal")