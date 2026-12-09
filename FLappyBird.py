import tkinter as tk
import random

# Game window
WIDTH = 500
HEIGHT = 700

root = tk.Tk()
root.title("Flappy Bird")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="skyblue")
canvas.pack()

# Bird
bird_x = 100
bird_y = 300
bird_size = 20
bird_speed = 0

# Game settings
gravity = 0.5
jump_power = -9
pipe_speed = 4
pipe_width = 70
pipe_gap = 180

# Game variables
pipes = []
score = 0
started = False
game_over = False


# Draw bird
def draw_bird():
    canvas.delete("bird")

    canvas.create_oval(
        bird_x - bird_size,
        bird_y - bird_size,
        bird_x + bird_size,
        bird_y + bird_size,
        fill="yellow",
        outline="orange",
        width=2,
        tags="bird"
    )

    # Eye
    canvas.create_oval(
        bird_x + 5,
        bird_y - 10,
        bird_x + 10,
        bird_y - 5,
        fill="black",
        tags="bird"
    )

    # Beak
    canvas.create_polygon(
        bird_x + 15,
        bird_y,
        bird_x + 30,
        bird_y + 5,
        bird_x + 15,
        bird_y + 10,
        fill="orange",
        tags="bird"
    )


# Create a pipe
def create_pipe(x):
    gap_position = random.randint(200, 450)

    top_height = gap_position - pipe_gap // 2
    bottom_position = gap_position + pipe_gap // 2

    top_pipe = canvas.create_rectangle(
        x,
        0,
        x + pipe_width,
        top_height,
        fill="green",
        outline="darkgreen",
        width=3,
        tags="pipe"
    )

    bottom_pipe = canvas.create_rectangle(
        x,
        bottom_position,
        x + pipe_width,
        HEIGHT - 50,
        fill="green",
        outline="darkgreen",
        width=3,
        tags="pipe"
    )

    pipes.append({
        "x": x,
        "top": top_pipe,
        "bottom": bottom_pipe,
        "scored": False
    })


# Create starting pipes
def create_starting_pipes():
    create_pipe(350)
    create_pipe(650)


# Make bird jump
def jump(event=None):
    global bird_speed
    global started

    if game_over:
        restart()
        return

    started = True
    bird_speed = jump_power

    canvas.delete("start")


# Check collision
def check_collision():
    # Ceiling
    if bird_y - bird_size <= 0:
        return True

    # Ground
    if bird_y + bird_size >= HEIGHT - 50:
        return True

    bird_left = bird_x - bird_size
    bird_right = bird_x + bird_size
    bird_top = bird_y - bird_size
    bird_bottom = bird_y + bird_size

    for pipe in pipes:
        pipe_x = pipe["x"]

        if bird_right > pipe_x and bird_left < pipe_x + pipe_width:

            top_coords = canvas.coords(pipe["top"])
            bottom_coords = canvas.coords(pipe["bottom"])

            top_bottom = top_coords[3]
            bottom_top = bottom_coords[1]

            if bird_top < top_bottom:
                return True

            if bird_bottom > bottom_top:
                return True

    return False


# Update score
def update_score():
    canvas.delete("score")

    canvas.create_text(
        WIDTH // 2,
        50,
        text=str(score),
        font=("Arial", 35, "bold"),
        fill="white",
        tags="score"
    )


# Game over
def show_game_over():
    global game_over

    game_over = True

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 - 40,
        text="GAME OVER",
        font=("Arial", 40, "bold"),
        fill="red",
        tags="over"
    )

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 + 20,
        text="Press SPACE to restart",
        font=("Arial", 18, "bold"),
        fill="white",
        tags="over"
    )


# Restart game
def restart():
    global bird_y
    global bird_speed
    global score
    global started
    global game_over
    global pipes

    canvas.delete("all")

    bird_y = 300
    bird_speed = 0
    score = 0
    started = True
    game_over = False
    pipes = []

    draw_background()
    create_starting_pipes()
    update_score()
    draw_bird()


# Draw background
def draw_background():
    # Ground
    canvas.create_rectangle(
        0,
        HEIGHT - 50,
        WIDTH,
        HEIGHT,
        fill="brown",
        outline=""
    )

    # Grass
    canvas.create_rectangle(
        0,
        HEIGHT - 50,
        WIDTH,
        HEIGHT - 40,
        fill="green",
        outline=""
    )


# Main game loop
def game_loop():
    global bird_y
    global bird_speed
    global score

    if started and not game_over:

        # Gravity
        bird_speed = bird_speed + gravity
        bird_y = bird_y + bird_speed

        # Move pipes
        for pipe in pipes:

            pipe["x"] = pipe["x"] - pipe_speed

            canvas.move(
                pipe["top"],
                -pipe_speed,
                0
            )

            canvas.move(
                pipe["bottom"],
                -pipe_speed,
                0
            )

            # Add score
            if not pipe["scored"]:
                if pipe["x"] + pipe_width < bird_x:
                    pipe["scored"] = True
                    score = score + 1
                    update_score()

        # Delete pipes that leave screen
        for pipe in pipes[:]:

            if pipe["x"] + pipe_width < 0:

                canvas.delete(pipe["top"])
                canvas.delete(pipe["bottom"])

                pipes.remove(pipe)

        # Add new pipe
        if len(pipes) > 0:

            last_pipe = pipes[-1]

            if last_pipe["x"] < WIDTH - 250:
                create_pipe(WIDTH + 50)

        # Collision
        if check_collision():
            show_game_over()

        draw_bird()

    root.after(20, game_loop)


# Start screen
draw_background()

canvas.create_text(
    WIDTH // 2,
    250,
    text="FLAPPY BIRD",
    font=("Arial", 40, "bold"),
    fill="white",
    tags="start"
)

canvas.create_text(
    WIDTH // 2,
    320,
    text="Press SPACE to fly",
    font=("Arial", 20),
    fill="white",
    tags="start"
)

# Create pipes BEFORE game starts
create_starting_pipes()

draw_bird()
update_score()

# Space key
root.bind("<space>", jump)

# Start game
game_loop()

root.mainloop()
