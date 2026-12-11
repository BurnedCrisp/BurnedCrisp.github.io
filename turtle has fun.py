import turtle
import random
import _tkinter
try:
    w = turtle.Screen()
    t = turtle.Turtle()
    tt = turtle.Turtle()
    w.title("Turtle's Whiteboard")
    t.speed("fastest")
    t.shape("turtle")
    t.pensize(3)
    tt.speed("fastest")
    tt.shape("turtle")
    tt.pensize(3)
    w.setup(width= 1000, height= 800)
    colors = ["red", "yellow", "blue", "cyan", "pink", "black", "orange", "green"]
    angles = [0, 45, 90, 135, 180, 225, 270, 315, 360]
    inf = 1
    while inf == 1:
        t.color(random.choice(colors))
        t.right(random.randint(1, 360))
        t.forward(random.randint(1, 100))
        tt.color(random.choice(colors))
        tt.right(random.randint(1, 360))
        tt.forward(random.randint(1, 100))
except _tkinter.TclError, turtle.TurtleGraphicsError, turtle.Terminator:
    input("You have closed the window. Press Enter to finish.")