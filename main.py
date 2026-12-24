import turtle

from friend_code import calculate_friend_cos
from math_module import calculate_trig

sin_60, cos_60, sum_sq = calculate_trig(60)
sin_45, cos_45, _ = calculate_trig(45)

print(f"sin(60) = {sin_60:.2f}")
print(f"cos(60) = {cos_60:.2f}")
print(f"sin^2 + cos^2 = {sum_sq}") 
print(f"sin(45) = {sin_45:.2f}")

t = turtle.Turtle()
t.speed(3)
R = 200

t.penup()
t.goto(0, -R)
t.pendown()
t.color("blue")
t.circle(R)

x = cos_60 * R
y = sin_60 * R

t.penup()
t.goto(0, 0)
t.pendown()

t.color("red")
t.goto(x, 0)

t.color("green")
t.goto(x, y)

t.color("black")
t.goto(0, 0)
friend_cos_60 = calculate_friend_cos(60)
print(f"Косинус 60 градусов (от товарища) = {friend_cos_60:.2f}")
turtle.done()
