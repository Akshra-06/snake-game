
import turtle
WIDTH=500
HEIGHT=500
DELAY=100


def stamp_snake():
    for segment in snake:
        stamper.goto(segment[0],segment[1])
        if segment == snake[-1]:
            stamper.color('red')
        else:
            stamper.color('white')
        stamper.stamp()


offset={
    'up':(0,20),
    'down':(0,-20),
    'left':(-20,0),
    'right':(20,0)
}





def go_up():
    global snake_direction
    if snake_direction != 'down':
        snake_direction='up'

def go_down():
    global snake_direction
    if snake_direction != 'up':
        snake_direction='down'

def go_left():
    global snake_direction
    if snake_direction != 'right':
        snake_direction='left'

def go_right():
    global snake_direction
    if snake_direction != 'left':
        snake_direction='right'


def move_snake():
    stamper.clearstamps()
    newhead=snake[-1].copy()
    newhead[0]+=offset[snake_direction][0]
    newhead[1]+=offset[snake_direction][1]
    snake.append(newhead)
    snake.pop(0)
    stamp_snake()
    screen.ontimer(move_snake,DELAY)

screen=turtle.Screen()
screen.bgcolor('black')
screen.setup(WIDTH, HEIGHT)
screen.title('Snake Game')
screen.tracer(0)

screen.listen()
screen.onkey(go_up,'Up')
screen.onkey(go_down,'Down')
screen.onkey(go_left,'Left')
screen.onkey(go_right,'Right')

stamper=turtle.Turtle()
stamper.shape('square')
stamper.color('white')
stamper.penup()
snake=[[0,0],[20,0],[40,0],[60,0]]

snake_direction='up'



stamp_snake()
move_snake()
turtle.done()
