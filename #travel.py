#travel

choice = int(input("Press 1 for bike, press 2 for car:"))

if choice == 1:
    choice2 = int(input("Press 1 for scooty, press 2 for scooter:"))
    if choice2 == 1:
        print("You have chosen scooty")
    else:
        print("You have chosen scooter")
elif choice == 2:
    choice3 = int(input("Press 1 for sedan, press 2 for xuv:"))
    if choice3 == 1:
        print("You have chosen sedan")
    else:
        print("You have chosen xuv")
else:
    print("Wrong choice")