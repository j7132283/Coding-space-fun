print("Welcome to Grand line game!")
name=input("Enter your name:-")
print("Hi",name,", Here you can see two path ways. One is left and another one is right.")
path=input("Enter what you going to choose: ").lower()
if path=="left":
    print("""    You have choosed left path. This will lead you 
    to the cave where you have to find the hidden tresure.""")
    print("Now you are")
elif path=="right":
    print("""    Well you have chossed the right path. This will lead
    you to the person who wears RED T-SHIRT. He will give you a quest:)""")
    print("""    RED T-SHIRT Person:  Hi, my name is TanishGay, I already 
    got an information that you will come here.Your name is""", name,"""right?
    Hmm""")
    input("")
else:
    print("INVALID PATH")