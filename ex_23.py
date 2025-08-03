'''n = int(input("give n value:"))
i = 1
while i<=n:
    if i%2==0:
        print(i)
    i+=1'''



n = int(input("give n value:"))
i = 1
while i<=n:
    if not (i%2==0):
        i+=1
        continue
    print(i)
    i+=1