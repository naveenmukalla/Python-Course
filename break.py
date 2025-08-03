candies = 10
for i in range (candies):
    print("giving candy to a friend")
    if candies - i == 5:
        print("Only 5 candies left,stopping distribution")
        break
    