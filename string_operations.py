#len()
"""s = 'welcome'
R = 'hai hello'
print(len(s))
print(len(R))"""

#s.count()
'''s = 'welcome welcome'
print(s.count('e'))'''

#s.upper()
'''s = 'welcome'
print(s.upper())'''

#s.lower()
'''s = 'WELCOME'
print(s.lower())'''

#s.swapcase()
'''s = 'wELCom'
print(s.swapcase())'''

#s.title()
'''s = 'welcome to BVC college'
print(s.title())'''

#s.capitalize()
'''s = "welcome to BVC college"
print(s.capitalize())'''

#s.strip()
#s ="###Hello, world###"
s = "    Hello, world!   "
'''print(s.strip())   
print(s.lstrip())
print(s.rstrip())'''

#s.replace()
'''s ="Hello,World!"
print(s.replace('l','x'))'''

#s.startwith(prefix)
'''s = "Hello,world!"
print(s.startswith('H'))
print(s.startswith("Hello"))
print(s.startswith('e'))
print(s.startswith('world!'))'''

#s.endswith(prefix)
'''s = "Hello,world!"
print(s.endswith('H'))
print(s.endswith("Hello"))
print(s.endswith('!'))
print(s.endswith('world!'))'''

#s.split()
'''s = "apple,banana,mango,papaya"
print(s.split(","))'''
'''s = "A B C D E"
print(s.split(" "))'''

#s.join(iterable)
'''s =" "
word= ["Hello","world","!"]
print(s.join(word))'''

#s.find(substring)
'''s = "I want to become a Cricketer"
print(s.find("want"))
print(s.find("football"))'''
#for check the substring in the given index
'''s = "hello world"
print(s.find("world",6))'''

#s.rfind(substring)
'''s = "hello world hello"
print(s.rfind("hello"))
print(s.rfind("python"))'''

#s.index(substring)
'''s = "hello world hello"
print(s.index("hello"))
print(s.index("hi"))'''

#s.rindex(substring)
'''s = "hello world hello"
print(s.rindex("hello"))
print(s.rindex("hi"))'''

#s.isalpha()
'''s = "welcome"
print(s.isalpha())
w = "5 star rating"
print(w.isalpha())'''

#s.isalnum()
'''s = "5848"
w = "hello"
n = "4B3"
r = "4 b3"
e = "a&b"
print(s.isalnum())
print(w.isalnum())
print(n.isalnum())
print(r.isalnum())
print(e.isalnum())'''

#s.isdigit()
'''a = "4"
b = "welcome"
print(a.isdigit())
print(b.isdigit())'''

#s.islower() and s.isupper()
'''a = "welcome"
b = "WELCOME"
print(a.islower())
print(b.islower())
print(a.isupper())
print(b.isupper())'''

#s.isnumaric()
'''a = "7"
b = "4.5"
print(a.isnumeric())
print(b.isnumeric())'''

#s.isdecimal()
'''a = "7.5"
b = "4"
print(a.isdecimal())
print(b.isdecimal())'''

#s.isspace()
'''a = ""
b = " "
c = "\t\n"
d = " hello"
print(a.isspace())
print(b.isspace())
print(c.isspace())
print(d.isspace())'''