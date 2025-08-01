import turtle

win=turtle.Screen()
win.screensize(600,600)
win.bgcolor("black")
t=turtle.Turtle()
t.color("red")
a = 5
while True:
    t.forward(a)
    t.right(90)
    a+=3

turtle.done()
