import turtle
import time
import random

delay = 0.1
score = 0
wn = turtle.Screen()
wn.title("Snake Game - Nathan Melaku")
wn.bgcolor("blue")
wn.setup(width=600, height=600)


#def beginning_menu():
    #menu_pen = turtle.Turtle()
    #menu_pen.hideturtle()
   # menu_pen.color("white")
    #menu_pen.penup()
    #menu_pen.goto(0, 100)
    #menu_pen.write("SNAKE GAME", align="center", font=("Courier", 30, "bold"))
    #menu_pen.goto(0,0)
    #menu_pen.write("GET AS MUCH FOOD AS POSSIBLE BUT DO NOT HIT THE OBSTACLES OR GO OFF THE MAP", align="center", font=("Courier", 30, "bold"))
    #menu_pen.goto(0, -100)
    #menu_pen.write("CLICK BELOW TO START", align="center", font=("Courier", 18, "normal"))
    #return menu_pen

#game_started = False

#def start_game():
    #global game_started
    #if not game_started:
        #game_started = True
        #menu_pen.clear() # Removes the menu text
        #main_game_loop() # Call your existing game loop here
#game oever turtle
go = turtle.Turtle()
go.hideturtle()

wn.tracer(0) #animations off
#snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("red")
head.penup()
head.goto(0,0)
head.direction = "stop"

walls = []
max_walls = 5
def spawn_wall():
    wallss = turtle.Turtle()
    wallss.speed(0)
    wallss.shape("triangle")
    wallss.color("black")
    wallss.penup()
    walls.append(wallss)
    wallss.goto(random.randint(-290,290),random.randint(-290,290))
    wn.ontimer(spawn_wall, 5000)

    if len(walls) > max_walls:
        old_wall = walls.pop(0)
        old_wall.hideturtle()
    wn.ontimer(5000)
wn.ontimer(spawn_wall, 5000)
def movement():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y+20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y-20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x-20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x+20)

def go_up():
    head.direction = "up"
def go_down():
    head.direction = "down"
def go_right():
    head.direction = "right"
def go_left():
    head.direction = "left"

#snake food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("orange")
food.penup()
food.goto(0,100)

#objects




#wall spawner

#snake body
segments = []

#key bindings
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "d")
wn.onkeypress(go_right, "Right")

#main game loop

while True:
    wn.update()
    go.goto(0,0)
    #wall creator
    #spawn_wall()
    #collision checker for edges
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(2)
        head.goto(0,0)
        head.direction = "stop"
        go.write("GAME OVER", align="center", font=("Courier", 24, "bold"))
        go.penup()
        go.goto(0,150)
        go.write(f"Your Score is {score}", align = "center" ,font = ("Courier", 24, "bold"))
        wn.update()
        time.sleep(4)
        go.clear()
        score = 0
        for segment in segments:
            segment.goto(100000000, 1000000)
    #delete segments
        for wallss in walls:
            wallss.goto(10000000,10000000000000000)
        walls.clear
        segments.clear()
        

    #collision checker with food
    if head.distance(food) <20 :
        x = random.randint(-290,290)
        y = random.randint(-290,290)
        food.goto(x, y)
        score+=1
        
        #add segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("red")
        new_segment.penup()
        segments.append(new_segment)
    #collision checker with wall
    for wallss in walls:
        if head.distance(wallss) < 20:
            time.sleep(2)
            head.goto(0,0)
            head.direction = "stop"
            go.write("GAME OVER", align="center", font=("Courier", 24, "bold"))
            go.penup()
            go.goto(0,150)
            go.write(f"Your Score is {score}", align = "center" ,font = ("Courier", 24, "bold"))

            wn.update()
            time.sleep(2)
            go.clear()
            score = 0
            for segment in segments:
                segment.goto(100000000, 1000000)
            for wallss in walls:
                wallss.goto(10000000000,1000000000000)
    #delete segments
            walls.clear()
            segments.clear()
            
            
            
            
    #move snake segments from end
    for i in range(len(segments)-1, 0, -1):
       x = segments[i-1].xcor()
       y = segments[i-1].ycor()
       segments[i].goto(x, y)
    #move segment 0 to where head was
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)


    movement()
    time.sleep(delay)
wn.mainloop()