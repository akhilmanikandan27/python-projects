name = input("Enter your name: ")
print("Welcome", name, "to this adventure!")


answer = input("You are at a crossroad. Where do you want to go? Type 'left' or 'right': ").lower()

if answer == "right":
    print("You fell into a hole.")
    print ("<<..Game Over..>>>" )
    print("Try Again later...")
    print("===============================")
    exit()

elif answer == "left":
    answer = input("You come to a lake. There is an island in the middle of the lake. Type 'wait' to wait for a boat. Type 'swim' to swim across: ").lower()

else:
    print("Invalid choice !!")
    print ("Game Over🚫")
    print("===============================")
    exit()

if answer == "swim":
    print("You were eaten by an alligator.")
    print ("<<..Game Over..>>>" )
    print("Try Again later...")
    print("===============================")
    exit()

elif answer == "wait":
    answer = input("You arrive at the island unharmed. There is a house with 3 doors. One red, one yellow and one blue. Which colour do you choose? ").lower()

else :
    print("Invalid choice!")
    print ("Game Over🚫")
    print("===============================")
    exit()

if answer == "red":
    print("It's a room full of fire. ")
    print ("<<..Game Over..>>>" )
    print("Try Again later...")
    print("===============================")


elif answer == "yellow":
    print("You found the treasure 💰")
    print("🎊....You Win....🎊")
    print("===============================")

elif answer == "blue":
    print("You enter a room full of monsters.")
    print ("<<..Game Over..>>>" )
    print("Try Again later...")
    print("===============================")

else:
    print("You choose a door that doesn't exist!")
    print("Game Over🚫")
    print("===============================")

