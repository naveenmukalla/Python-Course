weather = "sunny"
time_of_day = "night"

if weather == "sunny":
    if time_of_day == "day":
        print("You can play cricket.")
    else:
        print("You can play chess.")
elif weather == "rainy":
    print("You can play ludo.")
elif weather == "snowy":
    if time_of_day == "night":
        print("You can play free fire.")
    else:
        print("You can sleep")
else:
    print("having fun!")
print("end.")