
import turtle

# Set up the screen
WIDTH=500
HEIGHT=500
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.title('Turtle Stamp Example')
screen.bgcolor('black')

# Create a turtle object
stamper=turtle.Turtle()
stamper.shape('square')
stamper.color('white')
stamper.shapesize(50/20)
# stamper.stamp()
stamper.penup()

#to make a chess board
for row in range(12):
    for col in range(12):
        if (row + col) % 2 == 0:
            stamper.goto(col * 50 - WIDTH//2, row * 50 - HEIGHT//2)
            stamper.stamp()

