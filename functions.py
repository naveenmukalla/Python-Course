'''def sum(a,b):
    print(a+b)
sum(5,6)'''

#positional arguments
'''def add(a,b):
    return a+b
result=add(5,3)
print(result)'''

#keyword arguments
'''def add(a,b):
    return a+b
result=add(a=5,b=3)
print(result)'''

#default arguments
"""def add(a=7,b=3):
    return a+b
result1=add(a=5)
result2=add(a=5,b=3)
print(result1)
print(result2)"""

#lambda function
add = lambda x,y:x+y
result = add(3,5)
print(result)