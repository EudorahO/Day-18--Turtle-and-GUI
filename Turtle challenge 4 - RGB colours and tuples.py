import random
import turtle
from turtle import Turtle, Screen

jim = Turtle()
turtle.colormode(255)

def random_colour():
    r = random.randint (0,255)
    g = random.randint (0, 255)
    b = random.randint (0, 255)

    colour_tuple = (r,g,b)
    return colour_tuple

def draw_shape (num_sides):
    angle = 360 / num_sides
    for _ in range(num_sides):
        jim.forward(100)
        jim.right(angle)

for shape_side in range (3,11):
    jim.color(random_colour())
    draw_shape(shape_side)

screen =Screen()
screen.exitonclick()