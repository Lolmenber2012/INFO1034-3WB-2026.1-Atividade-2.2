from turtle import *
from time import sleep

t=Turtle()

def desenha_retangulo(x, y, larg, alt, color):
    t.pu()
    t.goto(x,y)
    t.pd()

    t.begin_fill()
    t.fillcolor(color)
    for _ in range(2):
        t.fd(larg)
        t.rt(90)
        t.fd(alt)
    t.end_fill()

def Itália ():
    desenha_retangulo(-200, 200, 50, 180, color)
    desenha_retangulo(-150, 200, 50, 180, color)
    desenha_retangulo(100, 200, 50, 180, color)
    
    
