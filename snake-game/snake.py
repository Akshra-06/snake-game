

import turtle

WIDTH=500
HEIGHT=500
DELAY=400

def stamp_snake():
    for segment in snake:
        stamper.goto(segment[0], segment[1])
        if segment == snake[-1]:
            stamper.color('red')
        else:
            stamper.color('white')
        stamper.stamp()
        
def move_snake():
    stamper.clearstamps()
    new_head=snake[-1].copy()
    new_head[0] += 20
    
    # Check if out of bounds
   
    
    snake.append(new_head)
    snake.pop(0)
    stamp_snake()
    
    screen.ontimer(move_snake, DELAY)

screen=turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor('black')
screen.title('Snake Game')
screen.tracer(0)

stamper=turtle.Turtle()
stamper.shape('square')
stamper.color('white')
stamper.penup()

snake=[[0,0],[20,0],[40,0],[60,0]]

stamp_snake()

move_snake()

turtle.done()
