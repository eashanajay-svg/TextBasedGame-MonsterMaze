## NAMES: Eashan Ajay, Rithik Natarajan, Anand Moukshith Guntuboyina
## Period: 6
## Date Last Edited: 10/21/2026
## Text monster game: The goal of this game is to beat the monsters and claim the prize at the end of the dungeon.
import random
# Map of the dungeon
map = [['sock', 'boss monster', '', '', '', '', 'stairsdown'], # top floor
       ['stairsdown', '', '', '', '', '', 'stairsup'], # second floor
       ['stairsup', '', '', '', '', '', 'stairsdown'], # third floor
       ['enter/exit', '', '', '', '', '', 'stairsup']] # fourth floor
          # ^ player starts here

#List of room to iterate through and assign to game
room_types = ['monster', 'sword', 'empty', 'magic stone']

#For loop to iterate through and assign random values to random floors
for index, i in enumerate(map):
    if index == 0:
        continue 

    if index % 2 == 1:
        map[index][random.randint(2,4)] = 'sword'
        map[index][random.randint(map[index].index('sword')+1,5)] = 'monster'
    else:
        map[index][random.randint(2,5)] = 'sword'
        map[index][random.randint(1,map[index].index('sword')-1)] = 'monster'
#Checks to make sure all items are generated to ensure that a player can win
is_stone_generated = False
for index, i in enumerate(map):
    for jindex, j in enumerate(i):
        if j == '':
            if is_stone_generated != True:
                map[index][jindex] = room_types[random.randint(1,3)]
            else:
                map[index][jindex] = room_types[random.randint(1,2)]

            if map[index][jindex] == 'magic stones':
                is_stone_generated = True


# Items in the player's possession
inventory = {}

# Initiates the player's current position in the dungeon
currentFloor = 3 # This is the "bottom floor"
currentRoom = 0 # This is the first empty on the bottom floor

# Keep track of whether the game is in progress or over (so we know when to stop the game loop)
playing = True

# Variables to add on later to see how many of each item a player gets
count_sword = 0
count_magicstones = 0
count_sock = 0

#To check if the boss has been defeated
beat_boss = False

# List to store every command entered
all_commands = []

#The story behind the game
print("Today is professional dress day! You forgot your dress sock in a dungeon :( Ms. Norris is very angry! Your quest is to retrieve your dress sock from the depths\nof the dungeon! If you're too late, you'll get a 95 quiz grade (oh the horror!) \nPlease enter 'help' to view all acceptable commands")

# while loop to play game
while playing:
    # Describe the room the player is in
    room = map[currentFloor][currentRoom]
    # If else statement to let the user know what room they are in
    if room == 'empty':
        print('The room gives off a profound sense of emptiness, making you feel lonely and bored.')
    else:
        print(f"In this room: {room}")

    # Get command from the player
    choice = input('Command? ').lower()
    all_commands.append(choice)
    # Store the last movement in a variable
    try:
        prev_movement = all_commands[-2]
    except:
        pass
    # Respond to command
    # Helps the user if they are stuck
    if choice == 'help':
        print("Acceptable commands: left, right, up, down, grab, fight, exit, inventory, help")

    # Elif statements to help the user move in a direction    
 
    elif choice == 'left':
        if currentRoom > 0:
            if room in ['monster', 'boss monster']:
                #If statement so the user can back up if they don't have an item to beat the monster
                if prev_movement != "right":
                    print("A monster blocks your way! You cannot pass!")
                    playing = False
                else:
                    currentRoom -= 1
            else:
                currentRoom -= 1
        else:
            #Prevents the user from going out of bounds
            print("You begin walking, but slam into a wall. It hurts. You have reached the edge of the dungeon in this direction")
    
    elif choice == 'right':
        if currentRoom < len(map[currentFloor]) - 1:
            if room in ['monster', 'boss monster']:
                #If statement so the user can back up if they don't have an item to beat the monster
                if prev_movement != "left":
                    print("A monster blocks your way! You cannot pass!")
                    playing = False
                else:
                    currentRoom +=1 
            else:
                currentRoom += 1
        else:
            #Prevents the user from going out of bounds
            print("You begin walking, but slam into a wall. It hurts. You have reached the edge of the dungeon in this direction")

    #Lets the user move up to another floor
    elif choice == 'up':
        if room != "stairsup":
            #Tells the user they can't move up if they aren't at a stair
            print("You cannot move up right now. Please find stairs that go up!")
        else:
            currentFloor -= 1
    
    # Lets the user move down the stairs to another floor
    elif choice == 'down':
        if room != "stairsdown":
            #Tells the user they can't move down if they aren't at a stair
            print("You cannot move down right now. Please find stairs that go down!")
        else:
            currentFloor += 1

    # Lets the user grab whatever item is in the rom
    elif choice == "grab":
        #Adds the item to the inventory
        items_total = sum(inventory.values())
        #If/Elif statement so the user can't have more than 3 items in their inventory
        if items_total >= 3:
            print("You cannot carry any more items! Your inventory is full, as you already have 3 items")
        elif room == "sword":
            count_sword += 1

            # Adds a sword to their inventory if the sword is in the room
            inventory["sword"] = count_sword

            # Clears the room
            map[currentFloor][currentRoom] = "empty"
            print("A sword was added to your inventory.")

        elif room == "magic stone":
            count_magicstones += 1

            #Adds a magic stone to their inventory if a magic stone is in the room
            inventory["magic stone"] = count_magicstones
            print("A magic stone was added to your inventory.")


            # Clears the room
            map[currentFloor][currentRoom] = "empty"

        elif room == "sock":
            if not beat_boss:
                print("You must defeat the boss first!")
            else:
                count_sock += 1
                inventory["sock"] = count_sock # Add sock to invenotry
                print("Congratulations! You have retrieved your sock! Now you must find the exit and escape the dungeon!")
                # Clears the room
                map[currentFloor][currentRoom] = "empty"
    


        elif room == "empty":
            # Tells the user that there's nothing in the room
            print("Nothing to grab here!")
    #Lets the user fight the monster
    elif choice == "fight":
        if room == "monster":
            if inventory.get("sword", 0) >= 1:
                count_sword -= 1
                inventory["sword"] = count_sword
                if inventory["sword"] == 0:
                    del inventory["sword"]
                    #If the user has a sword then they beat the monster
                print("The monster falls under the weight of your sword, but on your very last blow, your sword shatters.")

                map[currentFloor][currentRoom] = "empty"
            else: 
                print("You did not have a sword, so you were unable to defeat the monster.")
                playing = False
        #Makes the monster a boss fight
        elif room == "boss monster":
            #Checks to see if the user has a magic stone AND a sword
            if inventory.get("sword", 0) >= 1 and inventory.get("magic stone", 0) >= 1:
                count_sword -= 1
                count_magicstones -=1
                inventory["sword"] = count_sword
                if inventory["sword"] == 0:
                    del inventory["sword"]
                inventory["magic stone"] = count_magicstones
                if inventory["magic stone"] == 0:
                    del inventory["magic stone"]
                    #If they have both a sword and stone then they beat the monster
                print("The boss falls under the weight of your sword, sending its final howls enchoing through the dungeon.")
                map[currentFloor][currentRoom] = "empty"
                beat_boss = True
            else:
                #If they don't have one or the other, they lose the fight
                print("You did not have a sword and a magic stone, so you were unable to defeat the boss.")
                playing = False
        else:
            print("You sword slashes through the air with violent strikes, but there was no monster in the room to fight.")


    # Choice that shows the user what they have in their inventory
    elif choice == "inventory":
        for item in inventory.keys():
            print(f"{item}: {inventory[item]}")
    #Once the user gets the sock, they can exit and win the game
    elif choice == "exit":
            if beat_boss and inventory.get("sock", 0) >= 1:
                if currentFloor == 3 and currentRoom == 0:
                    print("You have succesfully exited the dungeon with your sock!")
                    playing = False
                #Otherwise, they cannot exit
                else:
                    print("The dungeons exit is not in this room.")
            else:
                print("You attempt to leave, but feel a compelling urge to recover your sock.")
    # Additional function: map - allows the user to see their current floor, also tells their current location on the floor 
    elif choice == "map":
        print("Current floor (4 is bottom and 1 is top):", currentFloor + 1)
        print("Current room (1 is left and 7 is right):", currentRoom + 1)
        print("Here's how your current floor looks:", map[currentFloor])
    
    else:
        print('Command not recognized. Type "help" to see all commands.')

    all_commands.append(choice)
    

#If the user wins, it prints that they won
if playing == False and beat_boss == True and inventory.get("sock", 0) >= 1 and map[currentFloor][currentRoom] == "enter/exit":
    print('You won the game! :)')
else:
    print("You lost the game")