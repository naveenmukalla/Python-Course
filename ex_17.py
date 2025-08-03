a = int(input("Enter marks percentage:"))
if a>=65:
    print("O grade")
elif a<65 and a>=55:
    print("S grade")
elif a<55 and a>=45:
    print("A grade")
elif a<45 and a>=35:
    print("B grade")
elif a<35 and a>=28:
    print("C grade")
elif a<28 and a>=24:
    print("D grade")
else:
    print("fail")