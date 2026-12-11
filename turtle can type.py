import turtle
import random
w = turtle.Screen()
t = turtle.Turtle()
t.right(90)
t.penup()
t.backward(300)
words = ["cool", "sweet", "sick", "awesome", "gabeyr"]
while True:
    t.write(random.choice(words), font=("Georgia", 20))
    t.forward(10)

w.mainloop()
