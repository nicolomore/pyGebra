import pygame as pg
import math
import random

userinput = input("Inserisci espressione: ")
fx = "sin(x)"
if userinput != "":
    fx = userinput
larghezza, altezza = 800, 600
origine = [0, 0]
scala = 40
posiniziale, colori, click, loop = None, None, False, True
pg.init()
schermo = pg.display.set_mode((larghezza, altezza), pg.HWSURFACE | pg.DOUBLEBUF)
orologio = pg.time.Clock()
traduttore = {"sin" : math.sin, "cos" : math.cos, "tan" : math.tan, "ln" : math.log, "log10" : math.log10, "arcsin" : math.asin,
            "arccos" : math.acos, "arctan" : math.atan, "sqrt" : math.sqrt, "cbrt" : math.cbrt, "e" : math.e, "pi" : math.pi,}

def coloriCasuali(numero):
    colori = []
    for i in range(numero):
        colori.append((random.randint(0, 255),random.randint(0, 255),random.randint(0, 255)))
    return colori

def grafico(inizio : tuple, fine : tuple, colore = (0, 0, 0), spessore = 2):
    pg.draw.line(schermo, colore, (larghezza / 2 + inizio[0], altezza / 2 - inizio[1]), (larghezza / 2 + fine[0], altezza / 2 - fine[1]), spessore)

def linea(inizio : tuple, fine : tuple, colore = (0, 0, 0), spessore = 2):
    pg.draw.line(schermo, colore, (inizio[0], altezza - inizio[1]), (fine[0], altezza - fine[1]), spessore)

def funzione(espressione : str, movimento : bool = None):
    global posiniziale, colori
    kw, kh = larghezza / 2 + origine[0] - int((larghezza / 2 + origine[0]) / scala) * scala, altezza / 2 + origine[1] - int((altezza / 2 + origine[1]) / scala) * scala
    espressioni = espressione.replace("x", "(x)").split(";")
    schermo.fill("white")
    pezzi, coordinate = [], []

    if movimento == True:
        origine[0] += pg.mouse.get_pos()[0] - posiniziale[0]
        origine[1] += -(pg.mouse.get_pos()[1] - posiniziale[1])

    posiniziale = pg.mouse.get_pos()

    while kw <= larghezza:
        linea((kw, 0), (kw, altezza), (206, 212, 222), 1)
        kw += scala

    while kh <= altezza:
        linea((0, kh), (larghezza, kh), (206, 212, 222), 1)
        kh += scala

    if colori is None:
        colori = coloriCasuali(len(espressioni))
    
    for j in range(len(espressioni)):
        i = 0
        x = -larghezza / (2 * scala)
        pezzi.append(espressioni[j].split("x"))
        coordinate.append([])
        while x <= larghezza / (2 * scala):
            try:
                coordinate[j].append((x * scala, eval(f'{x - origine[0] / scala}'.join(pezzi[j]), traduttore) * scala + origine[1]))
                if(i > 1):
                    grafico(coordinate[j][i - 2], coordinate[j][i - 1], colori[j])
                i += 1
            except:
                pass
            x += larghezza / (400 * scala)

    linea((0, altezza / 2 + origine[1]), (larghezza, altezza / 2 + origine[1]), "red")
    linea((larghezza / 2 + origine[0], 0), (larghezza / 2 + origine[0], altezza), "red")

funzione(fx)

while loop:
    for evento in pg.event.get():
        if evento.type == pg.MOUSEWHEEL:
            if(evento.y == 1):
                scala *= 1.05
            else:
                scala /= 1.05
            funzione(fx)
        if evento.type == pg.QUIT:
            loop = False
    if pg.mouse.get_pressed()[0] and not click:
        posiniziale = pg.mouse.get_pos()
        click = True
    elif pg.mouse.get_pressed()[0] and click:
        funzione(fx, True)
    elif not pg.mouse.get_pressed()[0] and click:
        click = False
        posiniziale = None
    orologio.tick(144)
    pg.display.flip()

pg.quit()