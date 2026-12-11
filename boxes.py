import turtle
import random
w = turtle.Screen()
t = turtle.Turtle()
w.bgcolor("black")
inf = 1
colors = [
    "red",
    "blue",
    "yellow"
]
angles = [
    90,
    180,
    270,
]
while inf == 1:
    t.forward(50)
    t.color(random.choice(colors))
    t.right(random.choice(angles))
    
