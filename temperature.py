temp = int(input("Enter temperature:"))
u = input("Enter units:")
if u=="F":
    print(f"temperature in Fahremheit:{temp*1.8+32}F")
elif u=="K":
    print(f"temperature in kelvin:{temp+32}K")
else:
    print(f"temperature in celcius:{temp}C")