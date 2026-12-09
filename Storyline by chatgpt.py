print("====================================")
print("       WELCOME TO ONE PIECE GAME")
print("====================================")

name = input("Enter your name: ")
print("\nHi", name + "!")
print("You are standing at the beginning of the Grand Line.")
print("There are two pathways in front of you.")
print("One path goes LEFT and the other goes RIGHT.")

path = input("\nWhich path are you going to choose? ").lower()

# ---------------- LEFT PATH ----------------


if path == "left":

    print("\nYou have chosen the LEFT path.")
    print("The path leads you into a dark and mysterious cave.")
    print("Legend says that a hidden treasure is somewhere inside.")

    print("\nYou enter the cave...")
    print("After walking for a while, you find two tunnels.")
    print("One tunnel goes UP and the other goes DOWN.")

    tunnel = input("\nWhich tunnel do you choose? ").lower()

    if tunnel == "up":

        print("\nYou chose the UP tunnel.")
        print("You climb the rocky tunnel carefully.")
        print("Suddenly, you find an old wooden chest!")

        chest = input("Do you want to OPEN the chest?(YES/NO) ").lower()

        if chest == "yes":

            print("\nYou slowly open the chest...")
            print("BOOM! A bright golden light comes from inside!")
            print("You found the legendary ONE PIECE!")
            print("\n🏆 CONGRATULATIONS,", name, "!")
            print("YOU HAVE COMPLETED THE TREASURE QUEST!")

        else:
            print("\nYou decide not to open the chest.")
            print("You walk away from the treasure...")
            print("Maybe another pirate will find it.")
            print("\nGAME OVER.")

    elif tunnel == "down":

        print("\nYou chose the DOWN tunnel.")
        print("The tunnel becomes darker and darker.")
        print("Suddenly...")
        print("A giant cave monster appears! 👹")

        fight = input("Do you want to FIGHT or RUN? ").lower()

        if fight == "fight":

            print("\nYou take out your weapon.")
            print("The monster attacks!")
            print("You dodge its attack and strike back.")
            print("After a long battle...")
            print("YOU DEFEATED THE MONSTER! ⚔️")

            print("\nBehind the monster, you discover a secret room.")
            print("Inside the room is a chest full of GOLD!")

            print("\n🏆 YOU WIN,", name + "!")
            print("You became the richest pirate on the Grand Line!")

        elif fight == "run":

            print("\nYou run as fast as you can!")
            print("The monster chases you...")
            print("Luckily, you escape the cave.")
            print("\nYou survived, but you didn't find the treasure.")
            print("GAME OVER.")

        else:
            print("\nYou stood there doing nothing.")
            print("The monster gets confused...")
            print("Then it eats you. 💀")
            print("GAME OVER.")

    else:
        print("\nINVALID TUNNEL!")
        print("You get lost inside the cave.")
        print("GAME OVER.")


# ---------------- RIGHT PATH ----------------

elif path == "right":

    print("\nWell, you have chosen the RIGHT path.")
    print("This path leads you to a mysterious person wearing a RED T-SHIRT.")

    print("\nYou walk for a few minutes...")
    print("You finally find him.")

    print("\nRED T-SHIRT Person:")
    print("Hi, my name is Tanish D Strawhat.")
    print("I already got information that you were coming here.")
    print("Your name is", name, "right?")

    answer = input("\nDo you say YES or NO? ").lower()

    if answer == "yes":

        print("\nTanish D Strawhat:")
        print("Hmm... I knew it.")
        print("I have a quest for you.")
        print("There is a legendary map hidden somewhere nearby.")
        print("Find the map and bring it back to me.")

        print("\nYou accept the quest.")
        print("TanishGay gives you three choices:")
        print("1. Search the forest")
        print("2. Search the old ship")
        print("3. Ask Tanish D Strawhat for more information")

        choice = input("\nWhat will you do? ")

        if choice == "1":

            print("\nYou enter the mysterious forest.")
            print("You search between the trees...")
            print("You find a strange-looking tree.")

            search = input("Do you search behind the tree? ").lower()

            if search == "yes":
                print("\nYou look behind the tree...")
                print("There it is! 🗺️")
                print("THE LEGENDARY MAP!")

                print("\nYou return to Tanish D Strawhat.")

                print("\nTanish D Strawhat:")
                print("Amazing!")
                print("You actually found it!")
                print("You have completed my quest.")

                print("\n🏆 QUEST COMPLETED!")
                print("Congratulations,", name + "!")

            else:
                print("\nYou decide not to search.")
                print("You return empty-handed.")
                print("QUEST FAILED.")

        elif choice == "2":

            print("\nYou walk towards the old ship.")
            print("The ship looks like it hasn't been used for 100 years.")

            enter = input("Do you enter the ship? ").lower()

            if enter == "yes":

                print("\nYou enter the ship...")
                print("CREAAAAK...")
                print("You hear footsteps behind you.")

                print("You turn around...")
                print("There is nobody there.")

                print("You search the captain's room.")
                print("You find an old treasure map! 🗺️")

                print("\nYou take the map back to TanishGay.")

                print("\nTanish D Strawhat:")
                print("Excellent work!")
                print("You have completed the quest!")

                print("\n🏆 YOU WIN!")

            else:
                print("\nYou refuse to enter the ship.")
                print("You return to TanishGay.")
                print("QUEST FAILED.")

        elif choice == "3":

            print("\nTanish D Strawhat:")
            print("The map is hidden somewhere where")
            print("the sea meets the forest.")

            print("\nYou suddenly realize...")
            print("There is a beach near the forest!")

            beach = input("Do you go to the beach? ").lower()

            if beach == "yes":

                print("\nYou run towards the beach.")
                print("You search near the rocks...")
                print("You find a bottle floating in the water.")

                print("Inside the bottle is the map! 🗺️")

                print("\n🏆 YOU FOUND THE SECRET MAP!")
                print("Tanish D Strawhat is impressed by your intelligence.")

            else:
                print("\nYou decide to stay where you are.")
                print("The quest remains unfinished.")
                print("GAME OVER.")

        else:
            print("\nINVALID CHOICE!")
            print("You confused Tanish D Strawhat.")
            print("He walks away.")
            print("GAME OVER.")

    elif answer == "no":

        print("\nTanish D Strawhat looks confused.")
        print("Tanish D Strawhat:")
        print("Then why did you come here? 🤨")
        print("He walks away.")

        print("\nYou are left alone.")
        print("GAME OVER.")

    else:

        print("\nTanish D Strawhat doesn't understand you.")
        print("He walks away.")
        print("GAME OVER.")


# ---------------- INVALID PATH ----------------

else:

    print("\nINVALID PATH!")
    print("You stand there wondering what to do...")
    print("Suddenly, a seagull steals your food. 🐦")
    print("GAME OVER.")


print("\n====================================")
print("             THE END")
print("====================================")