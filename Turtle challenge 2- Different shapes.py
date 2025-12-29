from turtle import Turtle, Screen

ben = Turtle()

ben.penup()
ben.setpos(x= -50, y= 100)
print(ben.pos())
ben.pendown()


# my code
# ben.color("IndianRed3")
# for _ in range (3):
#     ben.forward(100)
#     ben. right(120)
#
# ben.color("green4")
# for _ in range(4):
#     ben.forward(100)
#     ben.right(90)
#
# ben.color("DodgerBlue3")
# for _ in range(5):
#     ben.forward(100)
#     ben.right(72)
#
# ben.color("LightSalmon3")
# for _ in range(6):
#     ben.forward(100)
#     ben.right(60)
#
# ben.color("aquamarine3")
# for _ in range(7):
#     ben.forward(100)
#     ben.right(51.4)
#
#
# ben.color("DarkOliveGreen3")
# for _ in range(8):
#     ben.forward(100)
#     ben.right(45)
#
#
# ben.color("purple1")
# for _ in range(9):
#     ben.forward(100)
#     ben.right(40)
#
#
# ben.color("SlateGray3")
# for _ in range(10):
#     ben.forward(100)
#     ben.right(36)
#
#


# angela's code
import random

colours = ["IndianRed3", "green4", "DodgerBlue3", "LightSalmon3","aquamarine3",
           "DarkOliveGreen3", "purple1", "SlateGray3"]

def draw_shape (num_sides):
    angle = 360 / num_sides
    for _ in range(num_sides):
        ben.forward(100)
        ben.right(angle)

for shape_side in range (3,11):
    ben.color(random.choice(colours))
    draw_shape(shape_side)



screen = Screen()
screen.exitonclick()
