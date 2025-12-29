# draw line for 10 paces
# a gap for 10 paces
# repeat for 50 times
from turtle import Turtle, Screen, Pen

tim = Turtle()
tim.shape("turtle")
tim.color("CadetBlue")


for _ in range(10):
    tim.pendown()
    tim.forward(10)
    tim.up()
    tim.forward(10)



screen = Screen()
screen.exitonclick()