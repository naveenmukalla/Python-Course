a = int(input("Marks in Math:"))
b = int(input("Marks in Science:"))
c = int(input("Marks in English:"))
marks = a+b+c
avg = marks/3
p = avg*100
if p > 90:
    grade="A"
elif p>80 and p<=90:
    grade="B"
elif p>70 and p<=80:
    grade="C"
else:
    grade="fail"

print(f"Total marks:{marks}\nAvarage Marks:{avg}\nGrade:{grade}")