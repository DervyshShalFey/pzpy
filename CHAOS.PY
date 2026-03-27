import random
import turtle
from random import *
from turtle import *
shape('turtle')
pensize(5)


for i in range(36):
    x = random()
    y = random()
    z = random()
    pencolor(x, y, z)
    print(x, y, z)
    for j in range(4):
            forward(100)
            right(90)
    right(10)

done()