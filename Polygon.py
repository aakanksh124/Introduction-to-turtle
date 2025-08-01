import turtle

win=turtle.Screen()
win.screensize(400,400)
win.bgcolor("black")
t=turtle.Turtle()
t.color("red")
t.width(4)
t.fillcolor("red")
n = 6
a = 360/6
t.begin_fill()
for i in range(n):
    t.forward(100)
    t.right(a)
t.end_fill()

turtle.done()