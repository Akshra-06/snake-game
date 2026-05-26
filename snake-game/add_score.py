
import turtle
import random

WIDTH=500
HEIGHT=500
DELAY=400


def stamp_move():
    for segment in snake:
        stamper.goto(segment[0],segment[1])
        if segment == snake[-1]:
            stamper.color('red')
        else:
            stamper.color('white')
        stamper.stamp()

def move_snake():
    stamper.clearstamps()
    newhead=snake[-1].copy()
    newhead[0]+=offset[snake_direction][0]
    newhead[1]+=offset[snake_direction][1]
    if newhead in snake or newhead[0]< - WIDTH/2 or newhead[0]>WIDTH/2-20 or newhead[1]< - HEIGHT/2 or newhead[1]>HEIGHT/2-20:
        reset_game()
    else:
        snake.append(newhead)
        if not food_collision():
            snake.pop(0)
            
        else:
            global food_pos
            food.clearstamps()
            food_pos=place_food()
            food.goto(food_pos)
            food.stamp()
        stamp_move()
        screen.title(f'Snake Game. Score: {score}')
        screen.update()
        screen.ontimer(move_snake,DELAY)


def reset_game():
    global snake, snake_direction, score, food_pos
    screen.textinput("Game Over", f"Your score was {score}\nPress OK to restart")
    screen.listen()
    stamper.clearstamps()
    snake = [[0,0],[20,0],[40,0],[60,0]]
    snake_direction = 'up'
    score = 0
    food.clearstamps()
    food_pos = place_food()
    food.goto(food_pos)
    food.stamp()
    stamp_move()
    screen.update()
    move_snake()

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

offset={
    'up':(0,20),
    'down':(0,-20),
    'left':(-20,0),
    'right':(20,0)
}

screen.listen()
screen.onkey(go_up,"Up")
screen.onkey(go_down,"Down")
screen.onkey(go_left,"Left")
screen.onkey(go_right,"Right")

stamper=turtle.Turtle()
stamper.shape('circle')
stamper.color('yellow')
stamper.penup()

snake=[[0,0],[20,0],[40,0],[60,0]]
snake_direction='up'


def get_distance(pos1,pos2):
    x1=pos1[0]
    y1=pos1[1]
    x2=pos2[0]
    y2=pos2[1]
    distance=((y2-y1)**2+(x2-x1)**2)**0.5
    return distance

def place_food():
    x=random.randint(-WIDTH//2+20,WIDTH//2-20)
    y=random.randint(-HEIGHT//2+20,HEIGHT//2-20)
    return (x,y)

def food_collision():
    if get_distance(snake[-1],food_pos)<20:
        global score
        score += 1
        return True
    else:
        return False

score = 0

food=turtle.Turtle()
food.shape('circle')
food.color('yellow')
food.penup()
food.stamp()




reset_game()
turtle.done()