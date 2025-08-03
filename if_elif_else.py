#If condition 1 is true control if block 1 will be excuted and rest of the conditions skiped after control goes to next statement
#if condition 1 if false then control goes to condition 2 
#If condition 2 is true control if block 1 will be excuted and rest of the conditions skiped after control goes to next statement
#if condition 2 is false then control goes to condition 3  and so on...
#None of the condition is false then the control goes to else block after control goes to next statement otherwise only next statement will excuted



weather = input("Weather condition: ")
if weather == "sunny":
    print("You can play cricket.")
elif weather == "rainy":
    print("You can play ludo.")
elif weather == "cloudy":
    print("Enjoy with your frinds.")
else:
    print("Wathing TV.")
print("Having fun!")