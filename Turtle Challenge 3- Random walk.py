from turtle import Turtle, Screen
import random

colours = ["IndianRed3", "green4", "DodgerBlue3", "LightSalmon3","CadetBlue3",
           "DarkOliveGreen3", "purple1", "SlateGray3"]

direction_angle = [0, 90, 180, 270]

fin = Turtle()

fin.shapesize(0.3)
fin.width(3)
fin.speed("fast")


for _ in range (100):
    fin.color(random.choice(colours))
    fin.forward(20)
    fin.setheading(random.choice(direction_angle))








screen = Screen()
screen.exitonclick()