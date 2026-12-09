import os
import sys
import time
import random

# ==========================================
#        CYBER TERMINAL SIMULATOR
# ==========================================

# ANSI colors
GREEN = "\033[92m"
DARK_GREEN = "\033[32m"
CYAN = "\033[96m"
BLUE = "\033[94m"
RED = "\033[91m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
MAGENTA = "\033[95m"
RESET = "\033[0m"

# ------------------------------------------
# Clear screen
# ------------------------------------------

def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ------------------------------------------
# Slow typing effect
# ------------------------------------------

def type_text(text, speed=0.02):
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(speed)
    print()


# ------------------------------------------
# Loading bar
# ------------------------------------------

def loading(text, length=30):

    print()

    for i in range(length + 1):

        percent = int((i / length) * 100)

        bar = "█" * i + "░" * (length - i)

        print(
            f"\r{GREEN}{text} [{bar}] {percent}%{RESET}",
            end="",
            flush=True
        )

        time.sleep(random.uniform(0.02, 0.08))

    print()


# ------------------------------------------
# Fake boot sequence
# ------------------------------------------

def boot():

    clear()

    print(GREEN)

    print("""
 ██████╗██╗   ██╗██████╗ ███████╗██████╗
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
██║       ╚██╔╝  ██╔═══╝ ██╔══╝  ██╔══██╗
╚██████╗   ██║   ██║     ███████╗██║  ██║
 ╚═════╝   ╚═╝   ╚═╝     ╚══════╝╚═╝  ╚═╝
""")

    print(RESET)

    type_text(
        CYAN + "[SYSTEM] Initializing Cyber Terminal..." + RESET,
        0.03
    )

    loading("Loading kernel")

    loading("Loading security modules")

    loading("Initializing interface")

    print()

    type_text(
        GREEN + "[OK] SYSTEM READY" + RESET,
        0.03
    )

    time.sleep(1)


# ------------------------------------------
# Fake login
# ------------------------------------------

def login():

    clear()

    print(CYAN + "=" * 55)
    print("              CYBER TERMINAL LOGIN")
    print("=" * 55 + RESET)

    username = input("\nUsername: ")

    password = input("Password: ")

    print()

    print(YELLOW + "Authenticating..." + RESET)

    time.sleep(1)

    # Any username/password works
    if username:

        print(GREEN + "\nACCESS GRANTED" + RESET)

        time.sleep(1)

        return True

    else:

        print(RED + "\nACCESS DENIED" + RESET)

        return False


# ------------------------------------------
# Fake system scan
# ------------------------------------------

def system_scan():

    print(CYAN + "\n[ SYSTEM SCAN ]" + RESET)
    print("-" * 50)

    components = [
        "CPU",
        "Memory",
        "Storage",
        "Graphics",
        "Network Adapter",
        "Security Module",
        "Operating System"
    ]

    for item in components:

        time.sleep(random.uniform(0.2, 0.5))

        status = random.choice([
            "OK",
            "OK",
            "SECURE",
            "ONLINE"
        ])

        print(
            GREEN +
            f"[+] {item:<25} {status}" +
            RESET
        )

    print()


# ------------------------------------------
# Fake network scan
# ------------------------------------------

def network_scan():

    print(CYAN + "\n[ NETWORK SCAN SIMULATION ]" + RESET)
    print("-" * 50)

    fake_devices = [
        "ROUTER-ALPHA",
        "LAPTOP-07",
        "DESKTOP-42",
        "PHONE-RED",
        "SERVER-01",
        "IOT-DEVICE"
    ]

    for device in fake_devices:

        ip = (
            "192.168.1." +
            str(random.randint(2, 254))
        )

        time.sleep(random.uniform(0.3, 0.7))

        print(
            GREEN +
            f"[+] {device:<15} {ip:<18} ONLINE" +
            RESET
        )

    print(
        YELLOW +
        "\nSimulation complete. No real network activity performed." +
        RESET
    )

    print()


# ------------------------------------------
# Fake password cracking
# ------------------------------------------

def password_demo():

    print(MAGENTA + "\n[ PASSWORD SIMULATION ]" + RESET)
    print("-" * 50)

    fake_password = ""

    characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

    for i in range(12):

        fake_password += random.choice(characters)

        print(
            f"\rTesting: {fake_password}",
            end="",
            flush=True
        )

        time.sleep(0.15)

    print()

    loading("Running simulation", 20)

    print(
        GREEN +
        "\n[SIMULATION COMPLETE]" +
        RESET
    )

    print(
        YELLOW +
        "No real password was accessed." +
        RESET
    )

    print()


# ------------------------------------------
# Matrix effect
# ------------------------------------------

def matrix():

    print(GREEN)

    for i in range(35):

        line = ""

        for j in range(70):

            line += random.choice(
                "01ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            )

        print(line)

        time.sleep(0.03)

    print(RESET)


# ------------------------------------------
# Fake system information
# ------------------------------------------

def system_info():

    print(CYAN + "\nSYSTEM INFORMATION" + RESET)
    print("-" * 45)

    print("System       : CYBER-OS")
    print("Version      : 7.7.7")
    print("CPU          : Quantum Core X")
    print("Memory       : 64 GB")
    print("Security     : ACTIVE")
    print("Firewall     : ENABLED")
    print("Connection   : SECURE")
    print()


# ------------------------------------------
# Help menu
# ------------------------------------------

def help_menu():

    print(CYAN + """
╔════════════════════════════════════════════╗
║             AVAILABLE COMMANDS             ║
╠════════════════════════════════════════════╣
║ scan       - Fake system scan              ║
║ network    - Fake network scan             ║
║ crack      - Password simulation            ║
║ matrix     - Matrix animation              ║
║ info       - System information             ║
║ clear      - Clear terminal                 ║
║ help       - Show commands                  ║
║ exit       - Exit terminal                  ║
╚════════════════════════════════════════════╝
""" + RESET)


# ------------------------------------------
# Terminal
# ------------------------------------------

def terminal():

    while True:

        command = input(
            GREEN +
            "\nroot@cyber:~$ " +
            RESET
        ).lower().strip()

        if command == "scan":

            system_scan()

        elif command == "network":

            network_scan()

        elif command == "crack":

            password_demo()

        elif command == "matrix":

            matrix()

        elif command == "info":

            system_info()

        elif command == "help":

            help_menu()

        elif command == "clear":

            clear()

        elif command == "exit":

            print(
                YELLOW +
                "\nClosing Cyber Terminal..." +
                RESET
            )

            time.sleep(1)

            print(
                GREEN +
                "Connection terminated." +
                RESET
            )

            break

        elif command == "":

            continue

        else:

            print(
                RED +
                "Command not found. Type 'help'." +
                RESET
            )


# ==========================================
# START
# ==========================================

boot()

if login():

    time.sleep(1)

    clear()

    print(GREEN)

    print("""
╔════════════════════════════════════════════╗
║        CYBER TERMINAL v7.7.7              ║
║        SIMULATION MODE                    ║
╠════════════════════════════════════════════╣
║  Type 'help' to see available commands.   ║
╚════════════════════════════════════════════╝
""")

    print(RESET)

    terminal()