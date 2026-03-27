import turtle
from turtle import *

shape('turtle')
pensize(5)

pencolor('red')
for i in range(4):
    forward(100)
    right(90)

penup()
forward(200)
pendown()
pencolor('green')
right(60)
for i in range(3):   
    forward(115)
    right(120)

left(60)
penup()
forward(150)
pendown()
pencolor('blue')
right(36)
for i in range(5):   
    forward(67)
    right(72)

done()