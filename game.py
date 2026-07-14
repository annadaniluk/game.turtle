import turtle
import random
import time

wd = turtle.Screen()
wd.setup(width=900, height=600)
wd.bgcolor("#5c4033")
wd.tracer(0)

sn = turtle.Turtle()
sn.shape("triangle")
sn.color("red")
sn.penup()
sn.goto(0, 0)
sn.speed(0)

bdc = []
bd = turtle.Turtle()
bd.shape("square")
bd.color("green")
bd.penup()
bd.speed(0)
bd.hideturtle()




fd = turtle.Turtle()
fd.shape("circle")
fd.color("yellow")
fd.penup()
fd.speed(0)
fd.goto(random.randint(-430, 430), random.randint(-280, 280))



def dth():
    for sg in bdc:
        sg.hideturtle()
    bdc.clear()
    sn.goto(0, 0)
    sn.setheading(0)
    fd.goto(random.randint(-430, 430), random.randint(-280, 280))
    time.sleep(2)
def go_left():
    sn.left(90)

def go_right():
    sn.right(90)

def m():
    for index in range(len(bdc) - 1, 0, -1):
        x = bdc[index - 1].xcor()
        y = bdc[index - 1].ycor()
        bdc[index].goto(x, y)
    if len(bdc) > 0:
        x = sn.xcor()
        y = sn.ycor()
        bdc[0].goto(x, y)
    
    sn.forward(17)
    if sn.distance(fd) < 20 :
        fd.goto(random.randint(-430, 430), random.randint(-280, 280))
        nbd = turtle.Turtle()
        nbd.shape("square")
        nbd.color("green")
        nbd.penup()
        nbd.speed(0)
        if len(bdc) > 0:
            last_x = bdc[-1].xcor()

            last_y = bdc[-1].ycor()
            nbd.goto(last_x, last_y) 
        else:
            nbd.goto(sn.xcor(), sn.ycor())
            
        bdc.append(nbd)
        
    

wd.listen()
wd.onkey(go_right, "Right")
wd.onkey(go_left, "Left")

while True:
    wd.update()
    m()
    for sg in bdc[2:]:
         if sn.distance(sg) < 20 :
             dth()
    if abs(sn.xcor()) > 440 or abs(sn.ycor()) > 290:
        dth()
    time.sleep(0.1)


