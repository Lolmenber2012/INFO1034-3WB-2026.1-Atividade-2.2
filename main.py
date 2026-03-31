from turtle import *
from time import sleep
import turtle 

screen = turtle.Screen()
t= turtle.Turtle()
t.hideturtle()

def desenhar_circulo(x, y, raio, color):
    t.pu()
    t.goto(x,y)
    t.pd()

    t.begin_fill()
    t.fillcolor(color)
    t.circle(raio)
    t.end_fill()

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
        t.rt(90)
    t.end_fill()

def desenhar_coroa(x, y):
    t.pu()
    t.goto(x,y)
    t.pd()

    t.begin_fill()
    t.fillcolor('#DFCC03')
    
    for _ in range(3):
        t.fd(40)
        t.left(120)
    t.setposition(-65, y)
    for _ in range(3):
        t.fd(40)
        t.left(120)
    t.setposition(-25, y)
    for _ in range(3):
        t.fd(40)
        t.left(120)


            
    
        
    t.end_fill()     



def desenhar_estrelas(x,y):
    t.pu()
    t.goto(x,y)
    t.pd
    t.begin_fill()
    t.fillcolor('gold')

    for i in range(5):
        t.fd(10)
        t.right(144)
    
    t.setposition(x+5, y+20)
    for i in range(5):
                t.fd(10)
                t.right(144)
                
    t.setposition(x+11, y+15)
    for i in range(5):
                t.fd(10)
                t.right(144)
                
    t.setposition(x+17, y+15)
    for i in range(5):
                t.fd(10)
                t.right(144)
                
    t.setposition(x+23, y-20)
    for i in range(5):
                t.fd(10)
                t.right(144)
    t.end_fill()


    

   

   







#Bandeira da Itália
#Cores:#009246,white,#CE2B37
def Itália ():
    desenha_retangulo(-200, 200, 50, 100, '#009246')
    desenha_retangulo(-150, 200, 50, 100, 'white')
    desenha_retangulo(-100, 200, 50, 100, '#CE2B37')

#Bandeira da Polônia
#Cores:white,#DC153C
def Polônia():
    desenha_retangulo(-200, 200, 200, 100, 'white')
    desenha_retangulo(-200, 100, 200, 100, '#DC153C')

#Bandeira Belgica
#Cores:#000000,#FDDA25,#EF3340
def Belgica():
    desenha_retangulo(-200, 200, 50, 100, '#000000')
    desenha_retangulo(-150, 200, 50, 100, '#FDDA25')
    desenha_retangulo(-100, 200, 50, 100, '#EF3340')

#Bandeira da Bulgária
#Cores:white,#01966E,#D62512
def Bulgária():
    desenha_retangulo(-200, 200, 300, 100, 'white')
    desenha_retangulo(-200, 100, 300, 100, '#01966E')
    desenha_retangulo(-200, 0, 300, 100, '#D62512')
    

#Bandeira da Austria
#Cores:#C8112E, white
def Austria():
    desenha_retangulo(-200, 200, 300, 100, '#C8112E')
    desenha_retangulo(-200, 100, 300, 100, 'white')
    desenha_retangulo(-200, 0, 300, 100, '#C8112E')


#Bandeira da Rússia
#Cores:white, #0039A6, #D52B1E
def Rússia():
    desenha_retangulo(-200, 200, 300, 100, 'white')
    desenha_retangulo(-200, 100, 300, 100, '#0039A6')
    desenha_retangulo(-200, 0, 300, 100, '#D52B1E')

#Bandeira da Alemanha
#Cores: #000000, #DD0000, #FFCE01
def Alemanha():
    desenha_retangulo(-200, 200, 300, 100, '#000000')
    desenha_retangulo(-200, 100, 300, 100, '#DD0000')
    desenha_retangulo(-200, 0, 300, 100, '#FFCE01')

#Bandeira de Chade
#Cores:#002664, #FECB00, #C60B30
def Chade():
    desenha_retangulo(-200, 200, 50, 100, '#002664')
    desenha_retangulo(-150, 200, 50, 100, '#FECB00')
    desenha_retangulo(-100, 200, 50, 100, '#C60B30')


#Bandeira da França
#Cores:#012153, white, #D00921
def França():
    desenha_retangulo(-200, 200, 50, 100, '#012153')
    desenha_retangulo(-150, 200, 50, 100, 'white')
    desenha_retangulo(-100, 200, 50, 100, '#D00921')

#Bandeira da Holanda
#Cores:#A91B27, white, #204487
def Holanda():
    desenha_retangulo(-200, 200, 300, 100, '#A91B27')
    desenha_retangulo(-200, 100, 300, 100, 'white')
    desenha_retangulo(-200, 0, 300, 100, '#204487')
#Bandeira do Iêmen
#Cores:#CE1126, white, #000000
def Iêmen():
    desenha_retangulo(-200, 200, 300, 100, '#CE1126')
    desenha_retangulo(-200, 100, 300, 100, 'white')
    desenha_retangulo(-200, 0, 300, 100, '#000000')


#Bandeira da Colômbia
#Cores:#FFCD01, #003087, #C8112E
def Colômbia():
    desenha_retangulo(-200, 200, 300, 120, '#FFCD01')
    desenha_retangulo(-200, 80, 300, 100, '#003087')
    desenha_retangulo(-200, 0, 300, 100, '#C8112E')


#Bandeira do Gabão
#Cores:#019E60, #FCD215, #3A76C4
def Gabão():
    desenha_retangulo(-200, 200, 300, 100, '#019E60')
    desenha_retangulo(-200, 100, 300, 100, '#FCD215')
    desenha_retangulo(-200, 0, 300, 100, '#3A76C4')


#Bandeira da Ucrânia
#Cores:#0157B7, #FFD701
def Ucrãnia():
    desenha_retangulo(-200, 200, 300, 100, '#0157B7')
    desenha_retangulo(-200, 100, 300, 100, '#FFD701')

#Bandeira da Armênia
#Cores:#D90012, #0033A0, #F2A800
def Armênia():
    desenha_retangulo(-200, 200, 300, 100, '#D90012')
    desenha_retangulo(-200, 100, 300, 100, '#0033A0')
    desenha_retangulo(-200, 0, 300, 100, '#F2A800')


#Bandeira da Irlanda
#Cores:#179B62, white, #FF883D
def Irlanda():
    desenha_retangulo(-200, 200, 50, 100, '#179B62')
    desenha_retangulo(-150, 200, 50, 100, 'white')
    desenha_retangulo(-100, 200, 50, 100, '#FF883D')
    
#Bandeira de Mónaco
#Cores:#C71126, white
def Mónaco():
    desenha_retangulo(-200, 200, 200, 100, '#C71126')
    desenha_retangulo(-200, 100, 200, 100, 'white')
#Bandeira da Bangladesh
#Cores:#006747, #DA291C
def Bangladesh():
    desenha_retangulo(-200, 200, 300, 150, '#006747')
    desenhar_circulo(-50, 110, 25, '#DA291C')
 
#Bandeira da Nigéria
#Cores:#008751, white
def Nigéria():
    desenha_retangulo(-200, 200, 50, 100, '#008751')
    desenha_retangulo(-150, 200, 50, 100, 'white')
    desenha_retangulo(-100, 200, 50, 100, '#008751')

#Bandeira da Japão
#Cores:white, #BC002C
def Japão():
    desenha_retangulo(-200, 200, 300, 150, 'white')
    desenhar_circulo(-50, 110, 25, '#BC002C')

#Bandeira do Tajaquistão
#Cores:#CD0001, white, #026701, #DFCC03
def Tajaquistão():
    desenha_retangulo(-200, 200, 300, 100, '#CD0001')
    desenha_retangulo(-200, 100, 300, 100, 'white')
    desenha_retangulo(-200, 0, 300, 100, '#026701')
    desenhar_coroa(-105, 50)
    desenhar_estrelas(-115, 45)

#BPgi
#----------------------------------------------------------
t.speed(0)
Itália()
sleep(2)
t.clear()
Polônia()
sleep(2)
t.clear()
Belgica()
sleep(2)
t.clear()
Bulgária()
sleep(2)
t.clear()
Austria()
sleep(2)
t.clear()
Rússia()
sleep(2)
t.clear()
Alemanha()
sleep(2)
t.clear()
Chade()
sleep(2)
t.clear()
França()
sleep(2)
t.clear()
Holanda()
sleep(2)
t.clear()
Colômbia()
sleep(2)
t.clear()
Gabão()
sleep(2)
t.clear()
Ucrãnia()
sleep(2)
t.clear()
Armênia()
sleep(2)
t.clear()
Irlanda()
sleep(2)
t.clear()
Mónaco()
sleep(2)
t.clear()
Bangladesh()
sleep(2)
t.clear()
Nigéria()
sleep(2)
t.clear()
Japão()
sleep(2)
t.clear()
Tajaquistão()




























































































mainloop()
