print("The following pattern below will forma right angle triangle exactly 1 more than the one above")
n=int(input("Please enter how many rows you want underneath"))
for i in range (n):
    for j in range(i+1):
        print("*",end="")
    print()