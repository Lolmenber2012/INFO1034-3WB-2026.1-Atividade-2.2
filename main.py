from turtle import *
from time import sleep
import turtle 

screen = turtle.Screen()
t= turtle.Turtle()
t.hideturtle()

#Bandeira da Nigéria

def bandeiraNigéria():
    screen.title('Bandeira da Nigéria')
    t.speed(8) 
    t.pu()
    t.goto(-100, 100)
    t.pd()
    t.color('green')
    t.begin_fill()
    for _ in range(2):
        t.fd(75)
        t.rt(90)
        t.fd(200)
        t.rt(90)
    t.end_fill()
    
    t.pu()
    t.goto(100, 100)
    t.pd()
    t.color('green')
    t.begin_fill()
    for _ in range(2):
        t.fd(75)
        t.rt(90)
        t.fd(200)
        t.rt(90)
    t.end_fill() 
    t.hideturtle()

#Bandeira da Polônia
def BandeiradaPolônia():
     screen.title('Bandeira da Nigéria')
     t.speed(8)
     t.pu()
     t.goto(100,100)
     t.pd()
     t.color('red')
     t.begin_fill()
     for _ in range(2):
         t.fd(100)
         t.rt(90)
         t.fd(200)
         t.rt(90)
     t.end_fill()
     t.pu()
     t.goto(100, 100)
     t.pd()
     t.color('black')
     for _ in range(2):
         t.fd(200)
         t.rt(90)
         t.fd(200)
         t.rt(90)
     t.hideturtle()

#Bandeira do Taujiquistão

def retangulo1():
    t.pu()
    t.goto(-100, 300)
    t.pd()
    t.fillcolor('red')
    t.begin_fill()
    for _ in range(2):
        t.fd(100)
        t.rt(90)
        t.fd(50)
        t.rt(90)
    t.end_fill()
    t.pu()

def retangulo2():
    t.pu()
    t.goto(-100,250)
    t.pd()
    t.fillcolor('white')
    t.begin_fill()
    for _ in range(2):
        t.fd(100)
        t.rt(90)
        t.fd(50)
        t.rt(90)
    t.end_fill()
    t.pu()

def retangulo3():
        t.pu()
        t.goto(-100,200)
        t.pd()
        t.fillcolor('green')
        t.begin_fill()
        for _ in range(2):
            t.fd(100)
            t.rt(90)
            t.fd(50)
            t.rt(90)
        t.end_fill()
        t.pu()



retangulo1()
retangulo2()
retangulo3()

#Coroa 
t.pu()
t.goto(-78, 215)
t.pd()
t.color("#FFDE00")
t.begin_fill()

for _ in range(2):
    t.setheading(90)
    t.fd(30) 
    t.rt(150)
    t.fd(20)
    t.lt(120)
    t.fd(20)
    t.rt(150)
    t.fd(30)
t.end_fill() 

#Estrelas
posestrelas=[(-95, 220), (-80, 240), (-80, 240), (-60, 243), (-30, 240), (-15, 220), (-10, 220)]
for pos in posestrelas:
    t.pu()
    t.goto(pos)
    t.pd
    t.dot(8)
t.hideturtle()




#Belgica
def retangulo4():
    t.pu()
    t.goto(-100, 300)
    t.pd()
    t.fillcolor('black')
    t.begin_fill()
    for _ in range(2):
        t.fd(150)
        t.rt(90)
        t.fd(100)
        t.rt(90)
    t.end_fill()

def retangulo5():
    t.pu()
    t.goto(-50,300)
    t.pd()
    t.fillcolor('yellow')
    t.begin_fill()
    for _ in range(2):
        t.fd(150)
        t.rt(90)
        t.fd(100)
        t.rt(90)
    t.end_fill()

def retangulo6():
        t.pu()
        t.goto(0,300)
        t.pd()
        t.fillcolor('red')
        t.begin_fill()
        for _ in range(2):
            t.fd(150)
            t.rt(90)
            t.fd(50)
            t.rt(90)
        t.end_fill()
    
t.clear()
retangulo4()
retangulo5()
retangulo6()
t.clear()
BandeiradaPolônia()
t.clear()
bandeiraNigéria()










































































































mainloop()