import turtle

win=turtle.Screen()
win.screensize(400,400)
win.bgcolor("black")
t=turtle.Turtle()
t.color("red")
t.width(4)
t.fillcolor("red")
n = 3
a = 360/n
t.begin_fill()
for i in range(n):
    t.forward(100)
    t.left(a)
t.left(90)
t.penup()
t.forward(60)
t.pendown()
t.right(90)
for i in range(n):
    t.forward(100)
    t.right(a)
t.end_fill()

turtle.done()