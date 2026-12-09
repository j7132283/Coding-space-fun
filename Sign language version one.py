import tkinter as tk
from tkinter import messagebox
import time

# ============================================================
# SIGN LANGUAGE TRANSLATOR
# Python IDLE Project
# ============================================================

# ------------------------------------------------------------
# Sign dictionary
# ------------------------------------------------------------

SIGNS = {
    "HELLO": "👋",
    "HI": "👋",
    "BYE": "👋",
    "THANK YOU": "🙏",
    "THANK": "🙏",
    "SORRY": "🤲",
    "PLEASE": "🙏",
    "YES": "👍",
    "NO": "👎",
    "GOOD": "👍",
    "LOVE": "❤️",
    "HELP": "🆘",
    "WELCOME": "🤝",
    "I LOVE YOU": "🤟"
}

# Alphabet placeholders.
# Replace these later with actual ISL images.
ALPHABET = {
    "A": "🤟",
    "B": "✋",
    "C": "🤲",
    "D": "☝️",
    "E": "✊",
    "F": "👌",
    "G": "👉",
    "H": "🤞",
    "I": "🤟",
    "J": "🤟",
    "K": "✌️",
    "L": "🤟",
    "M": "✊",
    "N": "✊",
    "O": "👌",
    "P": "☝️",
    "Q": "👇",
    "R": "🤞",
    "S": "✊",
    "T": "👍",
    "U": "✌️",
    "V": "✌️",
    "W": "🖐️",
    "X": "☝️",
    "Y": "🤙",
    "Z": "☝️"
}

# ------------------------------------------------------------
# Window
# ------------------------------------------------------------

root = tk.Tk()
root.title("🤟 Sign Language Translator")
root.geometry("1000x700")
root.configure(bg="#101820")
root.resizable(False, False)

# ------------------------------------------------------------
# Colors
# ------------------------------------------------------------

BG = "#101820"
PANEL = "#17232D"
CYAN = "#00E5FF"
WHITE = "#FFFFFF"
GREEN = "#00FF9D"
GRAY = "#AAB7C4"
RED = "#FF4D6D"

# ------------------------------------------------------------
# Variables
# ------------------------------------------------------------

current_sign = 0
sign_list = []

# ------------------------------------------------------------
# Title
# ------------------------------------------------------------

title = tk.Label(
    root,
    text="🤟 SIGN LANGUAGE TRANSLATOR",
    font=("Arial", 28, "bold"),
    bg=BG,
    fg=CYAN
)

title.pack(pady=(20, 5))

subtitle = tk.Label(
    root,
    text="Type a word or sentence and see the corresponding sign",
    font=("Arial", 12),
    bg=BG,
    fg=GRAY
)

subtitle.pack(pady=(0, 20))

# ------------------------------------------------------------
# Input area
# ------------------------------------------------------------

input_frame = tk.Frame(
    root,
    bg=PANEL,
    highlightbackground=CYAN,
    highlightthickness=2
)

input_frame.pack(
    padx=40,
    pady=10,
    fill="x"
)

input_label = tk.Label(
    input_frame,
    text="TYPE HERE",
    font=("Arial", 11, "bold"),
    bg=PANEL,
    fg=GREEN
)

input_label.pack(anchor="w", padx=15, pady=(10, 2))

entry = tk.Entry(
    input_frame,
    font=("Arial", 20),
    bg="#0B1116",
    fg=WHITE,
    insertbackground=CYAN,
    relief="flat"
)

entry.pack(
    padx=15,
    pady=(0, 15),
    fill="x"
)

# ------------------------------------------------------------
# Sign display
# ------------------------------------------------------------

display_frame = tk.Frame(
    root,
    bg="#0B1116",
    width=500,
    height=300
)

display_frame.pack(
    padx=40,
    pady=20,
    fill="both",
    expand=True
)

display_frame.pack_propagate(False)

sign_label = tk.Label(
    display_frame,
    text="🤟",
    font=("Arial", 100),
    bg="#0B1116",
    fg=WHITE
)

sign_label.pack(
    pady=(35, 0)
)

word_label = tk.Label(
    display_frame,
    text="READY",
    font=("Arial", 24, "bold"),
    bg="#0B1116",
    fg=GREEN
)

word_label.pack(pady=10)

position_label = tk.Label(
    display_frame,
    text="Type something above",
    font=("Arial", 11),
    bg="#0B1116",
    fg=GRAY
)

position_label.pack()

# ------------------------------------------------------------
# Find signs
# ------------------------------------------------------------

def translate():

    global sign_list
    global current_sign

    text = entry.get().strip().upper()

    if text == "":
        messagebox.showwarning(
            "Empty Input",
            "Please type a word or sentence."
        )
        return

    words = text.split()

    sign_list = []

    # First check complete words.
    for word in words:

        if word in SIGNS:
            sign_list.append(
                (word, SIGNS[word])
            )

        else:
            # Spell unknown words letter by letter.
            for letter in word:

                if letter in ALPHABET:
                    sign_list.append(
                        (letter, ALPHABET[letter])
                    )

    if len(sign_list) == 0:

        messagebox.showerror(
            "No Sign",
            "I couldn't find a sign for this input."
        )

        return

    current_sign = 0

    show_sign()


# ------------------------------------------------------------
# Display current sign
# ------------------------------------------------------------

def show_sign():

    if not sign_list:
        return

    word, sign = sign_list[current_sign]

    sign_label.config(
        text=sign
    )

    word_label.config(
        text=word
    )

    position_label.config(
        text="Sign {} of {}".format(
            current_sign + 1,
            len(sign_list)
        )
    )


# ------------------------------------------------------------
# Previous sign
# ------------------------------------------------------------

def previous_sign():

    global current_sign

    if not sign_list:
        return

    current_sign -= 1

    if current_sign < 0:
        current_sign = len(sign_list) - 1

    show_sign()


# ------------------------------------------------------------
# Next sign
# ------------------------------------------------------------

def next_sign():

    global current_sign

    if not sign_list:
        return

    current_sign += 1

    if current_sign >= len(sign_list):
        current_sign = 0

    show_sign()


# ------------------------------------------------------------
# Clear
# ------------------------------------------------------------

def clear_text():

    global sign_list
    global current_sign

    entry.delete(0, tk.END)

    sign_list = []
    current_sign = 0

    sign_label.config(text="🤟")
    word_label.config(text="READY")
    position_label.config(
        text="Type something above"
    )


# ------------------------------------------------------------
# Buttons
# ------------------------------------------------------------

button_frame = tk.Frame(
    root,
    bg=BG
)

button_frame.pack(pady=15)

translate_button = tk.Button(
    button_frame,
    text="🤟 TRANSLATE",
    command=translate,
    font=("Arial", 13, "bold"),
    bg=GREEN,
    fg="#001A12",
    activebackground=CYAN,
    relief="flat",
    padx=25,
    pady=10,
    cursor="hand2"
)

translate_button.grid(
    row=0,
    column=0,
    padx=8
)

previous_button = tk.Button(
    button_frame,
    text="◀ PREVIOUS",
    command=previous_sign,
    font=("Arial", 12, "bold"),
    bg=PANEL,
    fg=WHITE,
    activebackground=CYAN,
    relief="flat",
    padx=20,
    pady=10,
    cursor="hand2"
)

previous_button.grid(
    row=0,
    column=1,
    padx=8
)

next_button = tk.Button(
    button_frame,
    text="NEXT ▶",
    command=next_sign,
    font=("Arial", 12, "bold"),
    bg=PANEL,
    fg=WHITE,
    activebackground=CYAN,
    relief="flat",
    padx=20,
    pady=10,
    cursor="hand2"
)

next_button.grid(
    row=0,
    column=2,
    padx=8
)

clear_button = tk.Button(
    button_frame,
    text="CLEAR",
    command=clear_text,
    font=("Arial", 12, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground="#FF7088",
    relief="flat",
    padx=25,
    pady=10,
    cursor="hand2"
)

clear_button.grid(
    row=0,
    column=3,
    padx=8
)

# ------------------------------------------------------------
# Enter key = translate
# ------------------------------------------------------------

entry.bind(
    "<Return>",
    lambda event: translate()
)

# ------------------------------------------------------------
# Start
# ------------------------------------------------------------

root.mainloop()
