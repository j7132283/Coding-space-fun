import turtle
import time
import random

# -----------------------------
# Game settings
# -----------------------------
WIDTH = 600
HEIGHT = 600
GRID = 20

delay = 0.10
score = 0
high_score = 0

# -----------------------------
# Screen
# -----------------------------
screen = turtle.Screen()
screen.title("Nokia Snake Game")
screen.bgcolor("#9bbc0f")       # Nokia LCD green
screen.setup(width=WIDTH, height=HEIGHT)
screen.tracer(0)

# -----------------------------
# Snake head
# -----------------------------
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("#0f380f")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# -----------------------------
# Food
# -----------------------------
food = turtle.Turtle()
food.speed(0)
food.shape("square")
food.color("#0f380f")
food.penup()

# -----------------------------
# Snake body
# -----------------------------
segments = []

# -----------------------------
# Score display
# -----------------------------
pen = turtle.Turtle()
pen.speed(0)
pen.color("#0f380f")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)

# -----------------------------
# Functions
# -----------------------------
def update_score():
    pen.clear()
    pen.write(
        "SCORE: {}   HIGH: {}".format(score, high_score),
        align="center",
        font=("Courier", 18, "bold")
    )


def place_food():
    x = random.randrange(-280, 281, GRID)
    y = random.randrange(-240, 241, GRID)
    food.goto(x, y)


def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


def move():
    if head.direction == "up":
        head.sety(head.ycor() + GRID)

    elif head.direction == "down":
        head.sety(head.ycor() - GRID)

    elif head.direction == "left":
        head.setx(head.xcor() - GRID)

    elif head.direction == "right":
        head.setx(head.xcor() + GRID)


def reset_game():
    global score, delay

    time.sleep(0.5)

    head.goto(0, 0)
    head.direction = "stop"

    for segment in segments:
        segment.goto(1000, 1000)

    segments.clear()

    score = 0
    delay = 0.10

    place_food()
    update_score()


# -----------------------------
# Keyboard controls
# -----------------------------
screen.listen()

screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")

# -----------------------------
# Start game
# -----------------------------
place_food()
update_score()

# -----------------------------
# Main game loop
# -----------------------------
while True:
    screen.update()

    # -------------------------
    # Wall collision
    # -------------------------
    if (
        head.xcor() > 290
        or head.xcor() < -290
        or head.ycor() > 290
        or head.ycor() < -290
    ):
        reset_game()

    # -------------------------
    # Food collision
    # -------------------------
    if head.distance(food) < 20:

        place_food()

        # Create new body segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("#306230")
        new_segment.penup()

        segments.append(new_segment)

        score += 10

        if score > high_score:
            high_score = score

        update_score()

        # Make game faster
        if delay > 0.04:
            delay -= 0.002

    # -------------------------
    # Move body
    # -------------------------
    for i in range(len(segments) - 1, 0, -1):
        x = segments[i - 1].xcor()
        y = segments[i - 1].ycor()
        segments[i].goto(x, y)

    # First segment follows head
    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    # -------------------------
    # Move snake
    # -------------------------
    move()

    # -------------------------
    # Self collision
    # -------------------------
    for segment in segments:
        if segment.distance(head) < 15:
            reset_game()
            break

    time.sleep(delay)