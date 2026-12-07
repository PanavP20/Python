print("Welcome to the Ride Builder")
print("Please pick a veichle choice")
print("1- Bike")
print("-Car")
choice = int(input("Enter either 1 or 2"))
print()
if choice == 1:
    print("Please choose ypur bike type")
    print(" 1 - Scooty")
    print("2 - Mountain Bike")
    print()
    bike_type =int(input("Enter either 1 or 2"))
    print()
    if bike_type == 1:
        print("You picked Scooty")
        print("Top speed 40km")
        print("Best used for City road trails")
    else:
        print("You picked Mountain Bike")
        print("Top speed 80km")
        print("Best used for off road trails")
elif choice == 2:
    print("Pick your car type")
