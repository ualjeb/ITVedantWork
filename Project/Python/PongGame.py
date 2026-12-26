# ==========================================
# PONG GAME - PYTHON TURTLE PROJECT
# ==========================================

import turtle

# ------------------------------------------
# 1. SCREEN SETUP & CONFIGURATION
# ------------------------------------------
# Initialize the game window
wn = turtle.Screen()
wn.title("Pong Game")
wn.bgcolor("black")  # Set background color to black for classic arcade look
wn.setup(width=800, height=600)  # Set window dimensions (800x600 pixels)

# tracer(0) turns off automatic screen updates. 
# This is crucial for games to prevent flickering and ensure smooth 60+ FPS animation 
# by allowing us to manually update the screen inside the main game loop.
wn.tracer(0)

# ------------------------------------------
# 2. GAME VARIABLES & SCORE SYSTEM
# ------------------------------------------
score_a = 0  # Score tracker for Player A (Left)
score_b = 0  # Score tracker for Player B (Right)

# ------------------------------------------
# 3. PADDLE A (LEFT PLAYER) SETUP
# ------------------------------------------
paddle_a = turtle.Turtle()
paddle_a.speed(0)  # Set maximum animation speed for the turtle object
paddle_a.shape("square")  # Base shape is a square, normal size(20,20)
paddle_a.color("white")
# Stretch the square into a rectangle: width=5 times normal, length=1 times normal (100px x 20px)
paddle_a.shapesize(stretch_wid=5, stretch_len=1) 
paddle_a.penup()  # Prevent drawing lines as the paddle moves
paddle_a.goto(-350, 0)  # Position it on the left side of the screen

# ------------------------------------------
# 4. PADDLE B (RIGHT PLAYER) SETUP
# ------------------------------------------
paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.color("white")
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.penup()
paddle_b.goto(350, 0)  # Position it on the right side of the screen

# ------------------------------------------
# 5. BALL SETUP
# ------------------------------------------
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.penup()
ball.goto(0, 0)  # Start the ball exactly in the center of the screen

# Ball velocity (speed and direction) variables:
# dx: change in x-coordinate per frame (horizontal speed/direction)
# dy: change in y-coordinate per frame (vertical speed/direction)
ball.dx = 0.15 
ball.dy = -0.15

# ------------------------------------------
# 6. SCOREBOARD DISPLAY SETUP
# ------------------------------------------
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()  # Hide the turtle cursor, we only want to see text

def update_scoreboard():
    """
    OPTIMIZATION: Helper function to avoid repeating 
    the scoreboard clearing and writing code when scores change or game resets.
    """
    pen.clear()
    pen.goto(0, 260)  # Position text near the top center
    pen.write(f"Player A: {score_a}  Player B: {score_b}", align="center", font=("Courier", 20, "normal"))

# Initial call to display score at start
update_scoreboard()

# ------------------------------------------
# 7. PADDLE MOVEMENT FUNCTIONS
# ------------------------------------------
def paddle_a_up():
    """Moves Player A's paddle up while keeping it within screen bounds."""
    y = paddle_a.ycor()  # Get current Y coordinate
    if y < 240:          # Boundary check: stop before hitting top wall
        paddle_a.sety(y + 20)

def paddle_a_down():
    """Moves Player A's paddle down while keeping it within screen bounds."""
    y = paddle_a.ycor()
    if y > -240:         # Boundary check: stop before hitting bottom wall
        paddle_a.sety(y - 20)

def paddle_b_up():
    """Moves Player B's paddle up while keeping it within screen bounds."""
    y = paddle_b.ycor()
    if y < 240:
        paddle_b.sety(y + 20)

def paddle_b_down():
    """Moves Player B's paddle down while keeping it within screen bounds."""
    y = paddle_b.ycor()
    if y > -240:
        paddle_b.sety(y - 20)

# ------------------------------------------
# 8. RESTART AND QUIT FUNCTIONS (NEW)
# ------------------------------------------
def restart_game():
    """Resets scores, resets ball position, and displays a restart message."""
    global score_a, score_b  # Allows modifying global score variables inside a function
    score_a = 0
    score_b = 0
    
    # Reset ball position and speed without recreating the window/paddles (no code repetition)
    ball.goto(0, 0)
    ball.dx = 0.15
    ball.dy = -0.15
    
    # Refresh the scoreboard display using our helper function
    update_scoreboard()
    
    # Create temporary text to show restart message
    msg_pen = turtle.Turtle()
    msg_pen.color("yellow")
    msg_pen.penup()
    msg_pen.hideturtle()
    msg_pen.goto(0, 0)
    msg_pen.write("Game Restarted!", align="center", font=("Courier", 24, "bold"))
    wn.update()
    
    # turtle.ontimer(fun, t): Executes a function after 't' milliseconds (800ms = 0.8 seconds).
    # lambda is an anonymous inline function used here so we can pass arguments or 
    # execute msg_pen.clear() after the delay without triggering it immediately.
    turtle.ontimer(lambda: msg_pen.clear(), 800)

def quit_game():
    """Displays a quit message and closes the game window."""
    pen.clear()
    pen.goto(0, 0)
    pen.write("Game Quitting...", align="center", font=("Courier", 30, "bold"))
    wn.update()
    
    # turtle.bye: A built-in turtle command that cleanly closes 
    # the active graphics window and ends the program.
    # We delay it by 1000 milliseconds (1 second) so the player can see the message.
    turtle.ontimer(turtle.bye, 1000)

# ------------------------------------------
# 9. KEYBOARD EVENT BINDINGS
# ------------------------------------------
wn.listen()  # Tell the window to expect keyboard inputs
# Bind specific keys to corresponding movement functions
wn.onkeypress(paddle_a_up, "w")       # Press 'W' to move left paddle up
wn.onkeypress(paddle_a_down, "s")     # Press 'S' to move left paddle down
wn.onkeypress(paddle_b_up, "Up")      # Press 'Up Arrow' to move right paddle up
wn.onkeypress(paddle_b_down, "Down")  # Press 'Down Arrow' to move right paddle down

# Game Control Keys
wn.onkeypress(restart_game, "r")      # Press 'r' to restart game
wn.onkeypress(quit_game, "q")         # Press 'q' to quit game

# ------------------------------------------
# 10. MAIN GAME LOOP
# ------------------------------------------
while True:
    # Manually refresh the screen frame (works with tracer(0) for smooth motion)
    wn.update()

    # --- Ball Movement Logic ---
    # Update ball position by adding dx and dy values every iteration
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # --- Wall Collision Logic (Top & Bottom Walls) ---
    # Top wall collision boundary (Window height is 600, so top is +300)
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1  # Reverse vertical direction (bounce downwards)

    # Bottom wall collision boundary (Bottom is -300)
    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1  # Reverse vertical direction (bounce upwards)

    # --- Scoring Logic (Left & Right Boundaries) ---
    # If ball goes past the right wall, Player A scores
    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1
        score_a += 1
        update_scoreboard()  # OPTIMIZATION: Replaced repetitive lines with helper call

    # If ball goes past the left wall, Player B scores
    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1
        score_b += 1
        update_scoreboard()  # OPTIMIZATION: Replaced repetitive lines with helper call

    # --- Paddle and Ball Collision Logic ---
    # Right Paddle Collision:
    # Checks if ball is moving right (dx > 0), positioned precisely where the paddle is (340 to 350 x-range),
    # and whether the ball's Y coordinate lines up with the paddle's current height (+/- 50 pixels).
    if (ball.dx > 0) and (340 < ball.xcor() < 350) and (paddle_b.ycor() - 50 < ball.ycor() < paddle_b.ycor() + 50):
        ball.setx(340)      # Prevent ball from clipping through paddle
        ball.dx *= -1       # Reverse horizontal direction (bounce back left)

    # Left Paddle Collision:
    # Checks if ball is moving left (dx < 0), positioned at the left paddle (-350 to -340 x-range),
    # and matches the left paddle's Y coordinate range.
    if (ball.dx < 0) and (-350 < ball.xcor() < -340) and (paddle_a.ycor() - 50 < ball.ycor() < paddle_a.ycor() + 50):
        ball.setx(-340)     # Prevent ball from clipping through paddle
        ball.dx *= -1       # Reverse horizontal direction (bounce back right)