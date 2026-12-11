import turtle
screen = turtle.Screen()
t = turtle.Turtle()
t.speed("fastest")
def move_forward():
  t.forward(2)
def move_backward():
    t.backward(2)
def turn_right():
    t.right(1)
def turn_left():
    t.left(1)
screen.listen()
screen.onkeypress(move_forward, "w")
screen.onkeypress(move_backward, "s")
screen.onkeypress(turn_right, "d")
screen.onkeypress(turn_left, "a")
turtle.done()
