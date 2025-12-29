from turtle import Turtle, Screen
import random
import turtle


turtle.colormode(255)


tim = Turtle()
tim.speed("fastest")
# tim.circle(100)
#
#
# tim.setheading(36)
# tim.circle(100)

def random_colour():
    r = random.randint (0,255)
    g = random.randint (0, 255)
    b = random.randint (0, 255)

    colour_tuple = (r,g,b)
    return colour_tuple

no_of_circles = int(input("How many circles do you want in your spirograph? "))

def angle_addition (user_choice):
    angle = 360 / user_choice
    return angle



starting_angle = 0

big_circle = False

while not big_circle:
    tim.color(random_colour())
    add_by =angle_addition(no_of_circles)
    if starting_angle < 360:
        tim.setheading(starting_angle)
        tim.circle(100)
        starting_angle += add_by
    else:
        big_circle = True


screen = Screen()
screen.exitonclick()