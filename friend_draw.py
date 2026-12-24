import turtle
import math

t = turtle.Turtle()
t.speed(3)
R = 200

t.penup()
t.goto(0, -R)
t.pendown()
t.color("purple")
t.circle(R)

angle = math.radians(45)
x = R * math.cos(angle)
y = R * math.sin(angle)

t.penup()
t.goto(0, 0)
t.pendown()

t.color("orange")
t.goto(x, 0)

t.color("cyan")
t.goto(x, y)

t.color("darkgreen")
t.goto(0, 0)

turtle.done()