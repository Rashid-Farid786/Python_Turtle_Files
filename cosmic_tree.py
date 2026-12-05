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
     t.clear()
     pen.clear()
     draw_tree(steps, interval)
     draw_stars(steps)
     draw_planets(steps)
     draw_moon(steps)
     draw_comet(steps)
     draw_nebula(steps)
     draw_galaxy(steps)
     draw_blackhole(steps)
     draw_supernova(steps)
     draw_asteroid_belt(steps)
     draw_space_station(steps)
     draw_alien_ship(steps)
     draw_satellite(steps)
     draw_space_debris(steps)
     draw_wormhole(steps)
     draw_quasar(steps)
     draw_pulsar(steps)