weather = input("Weather condition:")
time_of_day = input("Time of the day:")

if weather == "sunny":
    print("You can play cricket.")
elif weather == "rainy" or time_of_day == "day":
    print("You can play ludo.")
elif weather == "snowy" and time_of_day == "night":
    print("You can sleep.")
else:
    print("Wathing TV.")
print("Having fun!")