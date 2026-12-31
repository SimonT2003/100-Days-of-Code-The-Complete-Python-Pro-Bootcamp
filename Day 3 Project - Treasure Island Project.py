# Treasure Island Project
print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
first_decision = input("You're at a cross road. Where do you want to go? "
                  "Type 'left' or 'right' \n")
if first_decision == "right":
    print("Fall into a hole. Game Over.")

elif first_decision == "left":
    print("You've come to a lake. There is an island in middle of the lake.")
    second_decision = input("Type 'wait' to wait for a boat. "
                            "Type 'swim' to swim across.")
    if second_decision == "swim":
        print("Attacked by trout. Game Over.")

    elif second_decision == "wait":
        print("You arrived at the island unharmed. There is a house with 3 doors.")
        third_decision = input("One blue, one yellow, and one red. "
                               "Which color do you choose?")
        if third_decision == "blue":
            print("Eaten by beasts. Game Over.")

        elif third_decision == "red":
            print("Burned by fire. Game Over")

        else:
            print("You found the treasure! Game Over.")
