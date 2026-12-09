import tkinter as tk
from tkinter import messagebox

# ============================================================
# 🤟 SIGN LANGUAGE TRANSLATOR
# Complete Word + Letter Fallback Version
# ============================================================


# ============================================================
# SIGN DICTIONARY
# ============================================================
# These emojis are PLACEHOLDERS.
# Later you can replace them with real ISL images.
# ============================================================

SIGNS = {

    # ---------------- GREETINGS ----------------
    "HELLO": "👋",
    "HI": "👋",
    "HEY": "👋",
    "HII": "👋",
    "BYE": "👋",
    "GOODBYE": "👋",
    "WELCOME": "🤝",

    # ---------------- BASIC WORDS ----------------
    "I": "☝️",
    "ME": "☝️",
    "MY": "🙋",
    "MINE": "🙋",
    "YOU": "👉",
    "YOUR": "👉",
    "YOURS": "👉",
    "WE": "👥",
    "US": "👥",
    "OUR": "👥",
    "THEY": "👥",
    "THEM": "👥",
    "HE": "👨",
    "HIM": "👨",
    "SHE": "👩",
    "HER": "👩",
    "IT": "👉",
    "THIS": "👉",
    "THAT": "👉",
    "THESE": "👉",
    "THOSE": "👉",

    # ---------------- COMMON RESPONSES ----------------
    "YES": "👍",
    "YEAH": "👍",
    "YEP": "👍",
    "YUP": "👍",
    "NO": "👎",
    "NOPE": "👎",
    "NAH": "👎",
    "OK": "👌",
    "OKAY": "👌",
    "SURE": "👍",
    "MAYBE": "🤷",

    # ---------------- POLITE WORDS ----------------
    "PLEASE": "🙏",
    "THANK": "🙏",
    "THANKS": "🙏",
    "THANKYOU": "🙏",
    "SORRY": "🤲",
    "EXCUSE": "🙏",
    "EXCUSEME": "🙏",

    # ---------------- FEELINGS ----------------
    "HAPPY": "😊",
    "SAD": "😢",
    "ANGRY": "😡",
    "LOVE": "❤️",
    "LIKE": "❤️",
    "HATE": "😡",
    "EXCITED": "🤩",
    "BORED": "🥱",
    "TIRED": "😴",
    "SLEEPY": "😴",
    "SCARED": "😨",
    "AFRAID": "😨",
    "WORRIED": "😟",
    "NERVOUS": "😬",
    "CONFUSED": "😵",
    "SURPRISED": "😲",
    "PROUD": "😎",
    "SHY": "😊",
    "LONELY": "😔",
    "CALM": "😌",
    "SAFE": "🛡️",

    # ---------------- PEOPLE ----------------
    "PERSON": "🧑",
    "PEOPLE": "👥",
    "FRIEND": "🤝",
    "FRIENDS": "🤝",
    "BESTIE": "❤️",
    "BFF": "❤️",
    "FAMILY": "👨‍👩‍👧‍👦",
    "MOTHER": "👩",
    "MOM": "👩",
    "MUMMY": "👩",
    "FATHER": "👨",
    "DAD": "👨",
    "DADDY": "👨",
    "BROTHER": "👦",
    "SISTER": "👧",
    "BABY": "👶",
    "BOY": "👦",
    "GIRL": "👧",
    "MAN": "👨",
    "WOMAN": "👩",
    "TEACHER": "👨‍🏫",
    "STUDENT": "🧑‍🎓",
    "DOCTOR": "👨‍⚕️",
    "BOSS": "👔",

    # ---------------- DAILY LIFE ----------------
    "HOME": "🏠",
    "HOUSE": "🏠",
    "SCHOOL": "🏫",
    "COLLEGE": "🎓",
    "OFFICE": "🏢",
    "WORK": "💼",
    "JOB": "💼",
    "CLASS": "🏫",
    "ROOM": "🚪",
    "SHOP": "🛒",
    "MARKET": "🛒",
    "ROAD": "🛣️",
    "CAR": "🚗",
    "BUS": "🚌",
    "TRAIN": "🚆",
    "BIKE": "🏍️",
    "PHONE": "📱",
    "COMPUTER": "💻",
    "LAPTOP": "💻",
    "INTERNET": "🌐",

    # ---------------- FOOD ----------------
    "FOOD": "🍎",
    "EAT": "🍴",
    "EATING": "🍴",
    "DRINK": "🥤",
    "DRINKING": "🥤",
    "WATER": "💧",
    "MILK": "🥛",
    "TEA": "☕",
    "COFFEE": "☕",
    "BREAKFAST": "🍳",
    "LUNCH": "🍱",
    "DINNER": "🍽️",
    "SNACK": "🍿",
    "PIZZA": "🍕",
    "BURGER": "🍔",
    "CAKE": "🎂",
    "CHOCOLATE": "🍫",
    "ICECREAM": "🍦",
    "FRUIT": "🍎",

    # ---------------- ACTIONS ----------------
    "GO": "👉",
    "COME": "👈",
    "STOP": "✋",
    "WAIT": "✋",
    "HELP": "🆘",
    "LOOK": "👀",
    "SEE": "👀",
    "WATCH": "👀",
    "LISTEN": "👂",
    "HEAR": "👂",
    "SPEAK": "🗣️",
    "TALK": "🗣️",
    "SAY": "🗣️",
    "READ": "📖",
    "WRITE": "✍️",
    "LEARN": "📚",
    "STUDY": "📚",
    "TEACH": "👨‍🏫",
    "PLAY": "🎮",
    "SLEEP": "😴",
    "WAKE": "⏰",
    "WALK": "🚶",
    "RUN": "🏃",
    "SIT": "🪑",
    "STAND": "🧍",
    "OPEN": "🔓",
    "CLOSE": "🔒",
    "START": "▶️",
    "FINISH": "🏁",

    # ---------------- QUESTIONS ----------------
    "WHAT": "❓",
    "WHY": "❓",
    "WHERE": "📍",
    "WHEN": "⏰",
    "WHO": "❓",
    "WHICH": "❓",
    "HOW": "❓",
    "REALLY": "❓",

    # ---------------- TIME ----------------
    "TIME": "⏰",
    "TODAY": "📅",
    "TOMORROW": "➡️",
    "YESTERDAY": "⬅️",
    "NOW": "⏰",
    "LATER": "⏳",
    "SOON": "⏳",
    "MORNING": "🌅",
    "AFTERNOON": "☀️",
    "EVENING": "🌆",
    "NIGHT": "🌙",
    "DAY": "☀️",
    "WEEK": "📅",
    "MONTH": "📅",
    "YEAR": "📆",

    # ---------------- PLACES ----------------
    "HERE": "📍",
    "THERE": "📍",
    "HOSPITAL": "🏥",
    "PARK": "🌳",
    "RESTAURANT": "🍽️",
    "HOTEL": "🏨",
    "BEACH": "🏖️",
    "CITY": "🏙️",
    "VILLAGE": "🏡",

    # ---------------- CHAT WORDS ----------------
    "LOL": "😂",
    "LMAO": "🤣",
    "ROFL": "🤣",
    "OMG": "😱",
    "IDK": "🤷",
    "IDC": "🤷",
    "IK": "👍",
    "IKR": "😂",
    "IMO": "💭",
    "TBH": "💬",
    "FYI": "ℹ️",
    "BRB": "⏳",
    "GTG": "🏃",
    "G2G": "🏃",
    "TTYL": "👋",
    "ASAP": "⚡",
    "DM": "💬",
    "PM": "💬",
    "RN": "⏰",
    "NGL": "💬",
    "FR": "💯",
    "FRFR": "💯",
    "BTW": "💬",

    # ---------------- GEN-Z ----------------
    "SLAY": "💅",
    "GOAT": "🐐",
    "GOATED": "🐐",
    "FIRE": "🔥",
    "LIT": "🔥",
    "BASED": "😎",
    "W": "🏆",
    "L": "❌",
    "WIN": "🏆",
    "LOSS": "😢",
    "RIZZ": "😎",
    "VIBE": "✨",
    "VIBES": "✨",
    "AURA": "✨",
    "DRIP": "👕",
    "FLEX": "💪",
    "SUS": "🤨",
    "SUSSY": "🤨",
    "CAP": "🧢",
    "CRINGE": "😬",
    "GOOFY": "😂",
    "BRO": "🤝",
    "BRUH": "😐",
    "DUDE": "🤝",
    "GUYS": "👥",
    "REAL": "💯",
    "FACTS": "💯",
    "VALID": "✅",
    "MOOD": "😌",
    "SAME": "🤝",
    "RELATABLE": "😂",
    "ICONIC": "👑",
    "LEGEND": "👑",
    "LEGENDARY": "👑",

    # ---------------- SOCIAL MEDIA ----------------
    "LIKE": "❤️",
    "COMMENT": "💬",
    "SHARE": "📤",
    "FOLLOW": "👥",
    "UNFOLLOW": "👋",
    "POST": "📱",
    "STORY": "📱",
    "REEL": "🎥",
    "VIDEO": "🎥",
    "PHOTO": "📷",
    "PIC": "📷",
    "SELFIE": "🤳",
    "MEME": "😂",
    "VIRAL": "🔥",
    "TREND": "📈",
    "TRENDING": "🔥",
    "FAMOUS": "⭐",

    # ---------------- GAMING ----------------
    "GAME": "🎮",
    "GAMER": "🎮",
    "PLAYER": "🎮",
    "WINNER": "🏆",
    "LEVEL": "⬆️",
    "NOOB": "🎮",
    "PRO": "🏆",
    "GG": "🎮",
    "GGWP": "🏆",
    "OP": "🔥",
    "NERF": "⬇️",
    "BUFF": "⬆️",
    "RANK": "🏆",
    "RANKED": "🏆",

    # ---------------- REACTIONS ----------------
    "WOW": "😮",
    "AWW": "🥹",
    "YAY": "🎉",
    "OOPS": "😅",
    "COOL": "😎",
    "NICE": "👍",
    "AWESOME": "🤩",
    "AMAZING": "🤩",
    "GREAT": "👍",
    "PERFECT": "👌",
    "EXCELLENT": "🌟",
    "FUNNY": "😂",
    "FUN": "🎉",
    "WEIRD": "🤨",
    "CRAZY": "🤯",
    "SERIOUS": "😐",
    "JOKE": "😂",
    "KIDDING": "😂"
}


# ============================================================
# ALPHABET
# ============================================================
# These are placeholders.
# Replace them with actual ISL alphabet images later.
# ============================================================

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


# ============================================================
# WINDOW
# ============================================================

root = tk.Tk()

root.title("🤟 Sign Language Translator")

root.geometry("1000x720")

root.configure(
    bg="#101820"
)

root.resizable(
    False,
    False
)


# ============================================================
# COLORS
# ============================================================

BG = "#101820"
PANEL = "#17232D"
DARK = "#0B1116"

CYAN = "#00E5FF"
WHITE = "#FFFFFF"
GREEN = "#00FF9D"
GRAY = "#AAB7C4"
RED = "#FF4D6D"


# ============================================================
# VARIABLES
# ============================================================

sign_list = []

current_sign = 0

playing = False

timer_id = None

# Time per sign
# 2000 = 2 seconds
AUTO_SPEED = 2000


# ============================================================
# TITLE
# ============================================================

title = tk.Label(
    root,
    text="🤟 SIGN LANGUAGE TRANSLATOR",
    font=("Arial", 28, "bold"),
    bg=BG,
    fg=CYAN
)

title.pack(
    pady=(20, 5)
)


subtitle = tk.Label(
    root,
    text="Type a sentence • Words change automatically",
    font=("Arial", 12),
    bg=BG,
    fg=GRAY
)

subtitle.pack(
    pady=(0, 15)
)


# ============================================================
# INPUT AREA
# ============================================================

input_frame = tk.Frame(
    root,
    bg=PANEL,
    highlightbackground=CYAN,
    highlightthickness=2
)

input_frame.pack(
    padx=40,
    pady=5,
    fill="x"
)


input_label = tk.Label(
    input_frame,
    text="TYPE YOUR SENTENCE",
    font=("Arial", 11, "bold"),
    bg=PANEL,
    fg=GREEN
)

input_label.pack(
    anchor="w",
    padx=15,
    pady=(10, 3)
)


entry = tk.Entry(
    input_frame,
    font=("Arial", 20),
    bg=DARK,
    fg=WHITE,
    insertbackground=CYAN,
    relief="flat"
)

entry.pack(
    padx=15,
    pady=(0, 15),
    fill="x"
)


# ============================================================
# DISPLAY AREA
# ============================================================

display_frame = tk.Frame(
    root,
    bg=DARK,
    width=850,
    height=350
)

display_frame.pack(
    padx=40,
    pady=18
)

display_frame.pack_propagate(
    False
)


sign_label = tk.Label(
    display_frame,
    text="🤟",
    font=("Arial", 110),
    bg=DARK,
    fg=WHITE
)

sign_label.pack(
    pady=(20, 0)
)


word_label = tk.Label(
    display_frame,
    text="READY",
    font=("Arial", 28, "bold"),
    bg=DARK,
    fg=GREEN
)

word_label.pack(
    pady=5
)


position_label = tk.Label(
    display_frame,
    text="Type a sentence above",
    font=("Arial", 12),
    bg=DARK,
    fg=GRAY
)

position_label.pack()


# ============================================================
# SHOW SIGN
# ============================================================

def show_sign():

    global timer_id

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
        text="SIGN {} OF {}".format(
            current_sign + 1,
            len(sign_list)
        )
    )

    # Automatically move to next sign
    if playing:

        timer_id = root.after(
            AUTO_SPEED,
            automatic_next
        )


# ============================================================
# AUTOMATIC NEXT
# ============================================================

def automatic_next():

    global current_sign
    global playing
    global timer_id

    timer_id = None

    if not playing:
        return

    if current_sign < len(sign_list) - 1:

        current_sign += 1

        show_sign()

    else:

        # Translation finished
        playing = False

        play_button.config(
            text="▶ PLAY"
        )

        position_label.config(
            text="✓ TRANSLATION COMPLETE"
        )


# ============================================================
# TRANSLATE
# ============================================================

def translate():

    global sign_list
    global current_sign
    global playing
    global timer_id

    # Stop old animation
    playing = False

    if timer_id is not None:

        try:
            root.after_cancel(timer_id)
        except:
            pass

        timer_id = None

    # Get text
    text = entry.get().strip().upper()

    if text == "":

        messagebox.showwarning(
            "Empty Input",
            "Please type a word or sentence."
        )

        return

    # Split sentence into words
    words = text.split()

    sign_list = []

    # ========================================================
    # PROCESS EACH WORD
    # ========================================================

    for word in words:

        # Remove punctuation
        word = word.replace(".", "")
        word = word.replace(",", "")
        word = word.replace("!", "")
        word = word.replace("?", "")
        word = word.replace(";", "")
        word = word.replace(":", "")

        if word == "":
            continue

        # ----------------------------------------------------
        # RECOGNIZED WORD
        # Show complete word sign
        # ----------------------------------------------------

        if word in SIGNS:

            sign_list.append(
                (
                    word,
                    SIGNS[word]
                )
            )

        # ----------------------------------------------------
        # UNKNOWN WORD
        # Spell letter-by-letter
        # ----------------------------------------------------

        else:

            for letter in word:

                if letter in ALPHABET:

                    sign_list.append(
                        (
                            letter,
                            ALPHABET[letter]
                        )
                    )


    # ========================================================
    # NOTHING FOUND
    # ========================================================

    if not sign_list:

        messagebox.showerror(
            "No Sign",
            "I couldn't translate this input."
        )

        return


    # ========================================================
    # START AUTOMATIC TRANSLATION
    # ========================================================

    current_sign = 0

    playing = True

    play_button.config(
        text="⏸ PAUSE"
    )

    show_sign()


# ============================================================
# NEXT SIGN
# ============================================================

def next_sign():

    global current_sign
    global playing
    global timer_id

    if not sign_list:
        return

    playing = False

    if timer_id is not None:

        try:
            root.after_cancel(timer_id)
        except:
            pass

        timer_id = None

    if current_sign < len(sign_list) - 1:

        current_sign += 1

        show_sign()


# ============================================================
# PREVIOUS SIGN
# ============================================================

def previous_sign():

    global current_sign
    global playing
    global timer_id

    if not sign_list:
        return

    playing = False

    if timer_id is not None:

        try:
            root.after_cancel(timer_id)
        except:
            pass

        timer_id = None

    if current_sign > 0:

        current_sign -= 1

        show_sign()


# ============================================================
# PLAY / PAUSE
# ============================================================

def toggle_play():

    global playing

    if not sign_list:
        return

    if playing:

        playing = False

        play_button.config(
            text="▶ PLAY"
        )

    else:

        playing = True

        play_button.config(
            text="⏸ PAUSE"
        )

        show_sign()


# ============================================================
# CLEAR
# ============================================================

def clear_all():

    global sign_list
    global current_sign
    global playing
    global timer_id

    playing = False

    if timer_id is not None:

        try:
            root.after_cancel(timer_id)
        except:
            pass

        timer_id = None

    sign_list = []

    current_sign = 0

    entry.delete(
        0,
        tk.END
    )

    sign_label.config(
        text="🤟"
    )

    word_label.config(
        text="READY"
    )

    position_label.config(
        text="Type a sentence above"
    )

    play_button.config(
        text="▶ PLAY"
    )


# ============================================================
# BUTTONS
# ============================================================

button_frame = tk.Frame(
    root,
    bg=BG
)

button_frame.pack(
    pady=5
)


# TRANSLATE
translate_button = tk.Button(
    button_frame,
    text="🤟 TRANSLATE",
    command=translate,
    font=("Arial", 12, "bold"),
    bg=GREEN,
    fg="#001A12",
    activebackground=CYAN,
    relief="flat",
    padx=22,
    pady=10,
    cursor="hand2"
)

translate_button.grid(
    row=0,
    column=0,
    padx=5
)


# PREVIOUS
previous_button = tk.Button(
    button_frame,
    text="◀ PREVIOUS",
    command=previous_sign,
    font=("Arial", 11, "bold"),
    bg=PANEL,
    fg=WHITE,
    activebackground=CYAN,
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2"
)

previous_button.grid(
    row=0,
    column=1,
    padx=5
)


# PLAY / PAUSE
play_button = tk.Button(
    button_frame,
    text="▶ PLAY",
    command=toggle_play,
    font=("Arial", 11, "bold"),
    bg=CYAN,
    fg="#001820",
    activebackground=GREEN,
    relief="flat",
    padx=20,
    pady=10,
    cursor="hand2"
)

play_button.grid(
    row=0,
    column=2,
    padx=5
)


# NEXT
next_button = tk.Button(
    button_frame,
    text="NEXT ▶",
    command=next_sign,
    font=("Arial", 11, "bold"),
    bg=PANEL,
    fg=WHITE,
    activebackground=CYAN,
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2"
)

next_button.grid(
    row=0,
    column=3,
    padx=5
)


# CLEAR
clear_button = tk.Button(
    button_frame,
    text="CLEAR",
    command=clear_all,
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground="#FF7088",
    relief="flat",
    padx=22,
    pady=10,
    cursor="hand2"
)

clear_button.grid(
    row=0,
    column=4,
    padx=5
)


# ============================================================
# ENTER KEY
# ============================================================

entry.bind(
    "<Return>",
    lambda event: translate()
)


# ============================================================
# START
# ============================================================

root.mainloop()