import turtle
import random
import math
import colorsys
screen = turtle.Screen()
screen.setup(width=1000, height=850)
screen.bgcolor("#03020c")
screen.title("Cosmic Tree")
screen.colormode(1.0)
screen.tracer(5)

 t = turtle.Turtle()
 t.hiddeturtle()
 t.speed(0)

 pen = turtle.Turtle()
 pen.hideturtle()
 pen.speed(0)

 def refresh(steps, interval=4):