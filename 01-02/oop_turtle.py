
import turtle

# Define constants for screen dimensions
WIDTH=500
HEIGHT=500

# Set up the screen
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.title('Turtle OOP Example')
screen.bgcolor('black')

# Create a turtle object
my_turtle = turtle.Turtle()
my_turtle.shape('turtle')
my_turtle.color('red')

# Move the turtle in a square pattern
my_turtle.forward(100)
my_turtle.right(90)
my_turtle.forward(100)
my_turtle.right(90)
my_turtle.forward(100)
my_turtle.right(90)
my_turtle.forward(100)

# Finish
turtle.done()