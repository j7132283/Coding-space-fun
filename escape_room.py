import time
import random

# ============================================================
# THE LAST HOUR - ESCAPE ROOM
# ============================================================

GAME_TIME = 30 * 60  # 30 minutes

inventory = []
score = 0
hints_used = 0
game_start = time.time()

rooms = {
    "reception": {
        "name": "Reception",
        "description": """
You are standing in the abandoned laboratory reception.
Dust covers the floor. A broken security camera points at you.

There is a locked drawer, an old clock, and a computer terminal.
"""
    },

    "laboratory": {
        "name": "Laboratory",
        "description": """
Rows of strange equipment fill the laboratory.

You see:
- A locked chemical cabinet
- A desk covered with papers
- A strange colored panel
"""
    },

    "security": {
        "name": "Security Room",
        "description": """
Monitors cover one wall. Most of them are dead.

One monitor still works.

A metal cabinet sits underneath the monitors.
"""
    },

    "control": {
        "name": "Control Room",
        "description": """
You have reached the main control room.

A giant screen displays:

    WARNING
    LABORATORY SELF-DESTRUCT SEQUENCE ARMED

A keypad beside the exit requires a 4-digit code.
"""
    }
}


# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def show_status():
    global score

    elapsed = int(time.time() - game_start)
    remaining = GAME_TIME - elapsed

    if remaining < 0:
        remaining = 0

    minutes = remaining // 60
    seconds = remaining % 60

    print("\n" + "=" * 60)
    print(f"TIME REMAINING: {minutes:02d}:{seconds:02d}")
    print(f"SCORE: {score}")
    print(f"INVENTORY: {', '.join(inventory) if inventory else 'Empty'}")
    print("=" * 60)


def check_time():
    elapsed = time.time() - game_start

    if elapsed >= GAME_TIME:
        print("\n" + "=" * 60)
        print("💥 SELF-DESTRUCT ACTIVATED!")
        print("=" * 60)
        print("You ran out of time.")
        print("GAME OVER.")
        return False

    return True


def add_item(item):
    if item not in inventory:
        inventory.append(item)
        print(f"\n✓ You obtained: {item}")


def has_item(item):
    return item in inventory


def remove_item(item):
    if item in inventory:
        inventory.remove(item)


def hint(text, cost=20):
    global score, hints_used

    hints_used += 1

    if score < cost:
        print("\nYou don't have enough score for a hint.")
        return

    score -= cost

    print(f"\n💡 HINT (-{cost} points):")
    print(text)


def pause():
    input("\nPress ENTER to continue...")


# ============================================================
# INTRODUCTION
# ============================================================

def introduction():
    print("""
╔════════════════════════════════════════════════════════════╗
║                      THE LAST HOUR                         ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║ You wake up inside an abandoned research laboratory.      ║
║                                                            ║
║ The doors are locked.                                     ║
║                                                            ║
║ Suddenly, a computer comes alive...                       ║
║                                                            ║
║       "SECURITY LOCKDOWN ACTIVATED."                      ║
║                                                            ║
║       "SELF-DESTRUCT IN 30 MINUTES."                      ║
║                                                            ║
║ Find the escape code before it's too late.                ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
""")

    input("Press ENTER to begin...")


# ============================================================
# RECEPTION
# ============================================================

def reception():
    global score

    while True:
        if not check_time():
            return False

        show_status()

        print("""
YOU ARE IN THE RECEPTION

1. Examine the clock
2. Examine the locked drawer
3. Examine the computer
4. Search the room
5. Move to laboratory
6. Show inventory
7. Get hint
8. Quit
""")

        choice = input("Choose an action: ").strip()

        if choice == "1":
            print("""
The old clock has stopped.

It displays:

                 3:15

A small note underneath says:

"Time reveals more than you think."
""")

        elif choice == "2":
            if has_item("Drawer Key"):
                print("\nYou already opened the drawer.")
            else:
                print("""
The drawer is locked.

There is a tiny keyhole.
Maybe the key is somewhere nearby.
""")

        elif choice == "3":
            print("""
The computer asks for a password.

On the screen:

    "The password is hidden in plain sight."

You notice the laboratory logo:

             LAB-731
""")

            answer = input("Enter password: ").strip().upper()

            if answer == "LAB-731":
                print("""
✓ COMPUTER UNLOCKED

The computer displays:

"THE CLOCK SHOWS 3:15."

"Use the hour and minute as the first clue."

You also find a small key inside the computer case.
""")
                add_item("Drawer Key")
                score += 50

            else:
                print("✗ Incorrect password.")

        elif choice == "4":
            print("""
You search the reception carefully.

Behind the desk you discover a small piece of paper:

    "The first room hides the key.
     The second room hides the answer."
""")

        elif choice == "5":
            print("\nYou walk into the laboratory.")
            return "laboratory"

        elif choice == "6":
            print(f"\nInventory: {inventory}")

        elif choice == "7":
            hint(
                "Look carefully at the computer and the laboratory logo."
            )

        elif choice == "8":
            print("\nYou abandoned the mission.")
            return False

        else:
            print("Invalid choice.")


# ============================================================
# LABORATORY
# ============================================================

def laboratory():
    global score

    while True:
        if not check_time():
            return False

        show_status()

        print("""
YOU ARE IN THE LABORATORY

1. Examine chemical cabinet
2. Examine desk
3. Examine colored panel
4. Search the room
5. Return to reception
6. Move to security room
7. Show inventory
8. Get hint
""")

        choice = input("Choose an action: ").strip()

        if choice == "1":

            if not has_item("Drawer Key"):
                print("""
The chemical cabinet is locked.

You need a key.
""")

            elif has_item("Chemical Key"):
                print("\nThe cabinet is already open.")

            else:
                print("""
You use the drawer key.

The cabinet opens.

Inside you find a strange card:

    RED = 7
    BLUE = 3
    GREEN = 9
    YELLOW = 5

There is also a note:

    "Follow the colors in the correct order."
""")

                add_item("Color Card")
                score += 40

        elif choice == "2":
            print("""
You examine the desk.

A handwritten note says:

    "The order begins with the color
     of blood and ends with sunlight."

You recognize:

    Blood → RED
    Sunlight → YELLOW
""")

        elif choice == "3":

            if not has_item("Color Card"):
                print("""
The panel has four buttons:

RED   BLUE   GREEN   YELLOW

You don't know the correct sequence yet.
""")

            else:
                print("""
The panel asks:

Enter the four colors in the correct order.

Hint from the note:

Blood → ?
Sunlight → ?

Available:
RED
BLUE
GREEN
YELLOW
""")

                answer = input("Enter colors separated by spaces: ").strip().upper()

                correct = ["RED", "BLUE", "GREEN", "YELLOW"]

                if answer.split() == correct:
                    print("""
✓ CORRECT!

The panel opens.

Inside is a SECURITY PASS.
""")

                    add_item("Security Pass")
                    score += 100

                else:
                    print("✗ Incorrect sequence.")

        elif choice == "4":
            print("""
You search the room.

Behind a microscope you find another note:

    "RED begins the sequence.
     BLUE follows.
     GREEN comes next.
     YELLOW ends it."
""")

        elif choice == "5":
            return "reception"

        elif choice == "6":

            if not has_item("Security Pass"):
                print("""
The security room requires a Security Pass.
""")
            else:
                print("\nYou use the Security Pass.")
                return "security"

        elif choice == "7":
            print(f"\nInventory: {inventory}")

        elif choice == "8":
            hint(
                "The desk note gives you the order of the colors."
            )

        else:
            print("Invalid choice.")


# ============================================================
# SECURITY ROOM
# ============================================================

def security():
    global score

    while True:
        if not check_time():
            return False

        show_status()

        print("""
YOU ARE IN THE SECURITY ROOM

1. Examine monitor
2. Examine metal cabinet
3. Search the room
4. Enter security code
5. Return to laboratory
6. Move to control room
7. Show inventory
8. Get hint
""")

        choice = input("Choose an action: ").strip()

        if choice == "1":
            print("""
The working monitor shows CCTV footage.

Frame 1: Reception
Frame 2: Laboratory
Frame 3: Control Room

At the bottom of the screen you notice:

    8 - 2 - 6 - 4
""")

        elif choice == "2":
            if has_item("Master Key"):
                print("\nThe cabinet is already open.")

            else:
                print("""
The cabinet has a digital lock.

The monitor seems to contain the clue.
""")

        elif choice == "3":
            print("""
You search underneath the desk.

You discover a note:

    "Even numbers open the door."

The CCTV numbers might be important.
""")

        elif choice == "4":
            answer = input("Enter the 4-digit security code: ").strip()

            if answer == "8264":
                print("""
✓ SECURITY CODE ACCEPTED

The cabinet unlocks.

Inside is a MASTER KEY.
""")

                add_item("Master Key")
                score += 120

            else:
                print("✗ Wrong code.")

        elif choice == "5":
            return "laboratory"

        elif choice == "6":

            if not has_item("Master Key"):
                print("""
The control room door is locked.

You need the Master Key.
""")
            else:
                print("\nYou unlock the control room.")
                return "control"

        elif choice == "7":
            print(f"\nInventory: {inventory}")

        elif choice == "8":
            hint(
                "Look at the numbers shown on the working CCTV monitor."
            )

        else:
            print("Invalid choice.")


# ============================================================
# CONTROL ROOM
# ============================================================

def control():
    global score

    while True:
        if not check_time():
            return False

        show_status()

        print("""
YOU ARE IN THE CONTROL ROOM

1. Examine main screen
2. Examine keypad
3. Search control room
4. Enter escape code
5. Show inventory
6. Get hint
""")

        choice = input("Choose an action: ").strip()

        if choice == "1":
            print("""
The screen says:

    SELF-DESTRUCT SEQUENCE

    FINAL CODE REQUIRED

A message appears:

    "Combine the first clue with
     the security room's secret."
""")

        elif choice == "2":
            print("""
The keypad has four buttons:

1  2  3
4  5  6
7  8  9
    0
""")

        elif choice == "3":
            print("""
You find a final note:

    "The first clue gave you 3 and 15.
     The security room gave you 8, 2, 6, 4.

     Take the odd positions from the
     security sequence."
""")

        elif choice == "4":

            answer = input("Enter the final 4-digit escape code: ").strip()

            # Correct answer:
            # Security sequence = 8 2 6 4
            # Odd positions = 8 and 6
            # First clue: 3 and 15
            # We use the final digits of 3:15 -> 315
            # Final combination = 8635
            if answer == "8635":
                print("""
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║                    🚪 DOOR UNLOCKED!                      ║
║                                                            ║
║                 YOU ESCAPED THE LAB!                      ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
""")

                score += 300

                elapsed = int(time.time() - game_start)
                remaining = max(0, GAME_TIME - elapsed)

                print(f"Final Score: {score}")
                print(f"Time Remaining: {remaining // 60}:{remaining % 60:02d}")
                print(f"Hints Used: {hints_used}")

                if score >= 500:
                    print("\n🏆 RANK: MASTER DETECTIVE")
                elif score >= 350:
                    print("\n🥇 RANK: EXPERT ESCAPIST")
                else:
                    print("\n🥈 RANK: SURVIVOR")

                return True

            else:
                print("✗ Wrong escape code.")

        elif choice == "5":
            print(f"\nInventory: {inventory}")

        elif choice == "6":
            hint(
                "Look at the final note. It tells you how to combine "
                "the clock clue and security sequence."
            )

        else:
            print("Invalid choice.")


# ============================================================
# MAIN GAME
# ============================================================

def main():

    introduction()

    current_room = "reception"

    while current_room:

        if current_room == "reception":
            result = reception()

        elif current_room == "laboratory":
            result = laboratory()

        elif current_room == "security":
            result = security()

        elif current_room == "control":
            result = control()

        else:
            print("Unknown room.")
            break

        if result is True:
            print("\nThanks for playing THE LAST HOUR!")
            break

        elif result is False:
            break

        else:
            current_room = result


# ============================================================
# START GAME
# ============================================================

if __name__ == "__main__":
    main()