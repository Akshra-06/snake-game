
from random import choice
import turtle

WIDTH=500
HEIGHT=500
DELAY=20

def move_turtle():
    my_turtle.forward(2)
    my_turtle.right(1)
    my_turtle.color(choice(['yellow', 'red', 'blue', 'green', 'orange', 'purple']))
    screen.ontimer(move_turtle, DELAY)



screen=turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor('black')
screen.title('Turtle Animation Example')
screen.tracer(0)

my_turtle=turtle.Turtle()
my_turtle.shape('turtle')
my_turtle.color('red')
my_turtle.shapesize(300)

move_turtle()

turtle.done()