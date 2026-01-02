import turtle
import math

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Simple Bouncing Ball Animation")

# Create a ball
ball = turtle.Turtle()
ball.shape("circle")
ball.color("cyan")
ball.penup()
ball.speed(0)

# Ball properties
x = 0
y = 0
dx = 3 # horizontal speed
dy = 3 # vertical speed

# Animation loop
while True:
    # Move the ball
    x += dx
    y += dy
    
    # Bounce off walls
    if x > 290 or x < -290:
        dx *= -1
    if y > 290 or y < -290:
        dy *= -1
    
    # Update ball position
    ball.goto(x, y)
    
    # Small delay to control speed
    screen.update()