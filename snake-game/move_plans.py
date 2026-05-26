
import turtle

WIDTH=500
HEIGHT=500
DELAY=400

def stamp_snake():
    for segment in snake:
        stamper.goto(segment[0],segment[1])
        if segment == snake[-1]:
            stamper.color('red')
        else:
            stamper.color('white')
        stamper.stamp()

def stamp_move():
    stamper.clearstamps()
    newhead=snake[-1].copy()
    newhead[0]+=offsets[snake_direction][0]
    newhead[1]+=offsets[snake_direction][1]
    if newhead[0] > WIDTH/2 or newhead[0] < -WIDTH/2 or newhead[1] > HEIGHT/2 or newhead[1] < -HEIGHT/2:
        turtle.bye()
    else:
        
        snake.append(newhead)
        snake.pop(0)
        stamp_snake()
        screen.ontimer(stamp_move,DELAY)


def go_up():
    global snake_direction
    if snake_direction != 'down':
        snake_direction='up'

def go_down():
    global snake_direction
    if snake_direction!='up':
        snake_direction='down'

def go_left():
    global snake_direction
    if snake_direction != 'right':
        snake_direction='left'

def go_right():
    global snake_direction
    if snake_direction != 'left':
        snake_direction='right'

    
screen=turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor('black')
screen.title('Snake Game')
screen.tracer(0)



offsets={
    'up':(0,20),
    'down':(0,-20),
    'left':(-20,0),
    'right':(20,0)
}

screen.listen()
screen.onkey(go_up,'Up')
screen.onkey(go_down,'Down')
screen.onkey(go_left,'Left')
screen.onkey(go_right,'Right')

stamper=turtle.Turtle()
stamper.shape('circle')
stamper.color('white')
stamper.penup()

snake=[[0,0],[20,0],[40,0],[60,0]]
snake_direction='up'

stamp_snake()
stamp_move()
turtle.done()
