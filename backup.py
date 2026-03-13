import pygame
import math

userinput = input("Inserisci espressione: ")
fx = "sin(x)"
if userinput != "":
    fx = userinput
pygame.init()
def grafico(inizio : tuple, fine : tuple, colore = (0, 0, 0)):
    pygame.draw.line(schermo, colore, (larghezza / 2 + inizio[0], altezza / 2 - inizio[1]), (larghezza / 2 + fine[0], altezza / 2 - fine[1]), 2)

def linea(inizio : tuple, fine : tuple, colore = (0, 0, 0), spessore = 2):
    pygame.draw.line(schermo, colore, (inizio[0], altezza - inizio[1]), (fine[0], altezza - fine[1]), spessore)

def funzione(espressione : str, movimento : bool = None):
    global origine, posiniziale, deltax, deltay
    kw, kh = larghezza / 2 + deltax + origine[0] - int((larghezza / 2 + deltax + origine[0]) / scala) * scala, altezza / 2 + deltay + origine[1] - int((altezza / 2 + deltay + origine[1]) / scala) * scala
    espressioni = espressione.replace("x", "(x)").split(";")
    pezzi = []
    for formula in espressioni:
        pezzi.append(formula.split("x"))
    schermo.fill("white")
    coordinate = []
    for i in range(len(pezzi)):
        coordinate.append([])

    if movimento == True:
        deltax = pygame.mouse.get_pos()[0] - posiniziale[0]
        deltay = -(pygame.mouse.get_pos()[1] - posiniziale[1])
    elif movimento == False:
        origine[0] += deltax
        origine[1] += deltay
        deltax = 0
        deltay = 0

    while kw <= larghezza:
        linea((kw, 0), (kw, altezza), (206, 212, 222), 1)
        kw += scala

    while kh <= altezza:
        linea((0, kh), (larghezza, kh), (206, 212, 222), 1)
        kh += scala
    
    for j in range(len(pezzi)):
        i = 0
        x = -larghezza / (2 * scala)
        while x <= larghezza / (2 * scala):
            try:
                coordinate[j].append((x * scala, eval(f'{x - deltax / scala - origine[0] / scala}'.join(pezzi[j]), traduttore) * scala + deltay + origine[1]))
                if(i > 1):
                    grafico(coordinate[j][i - 2], coordinate[j][i - 1])
                i += 1
            except:
                pass
            x += larghezza / (400 * scala)
    linea((0, altezza / 2 + origine[1] + deltay), (larghezza, altezza / 2 + origine[1] + deltay), "red")
    linea((larghezza / 2 + origine[0] + deltax, 0), (larghezza / 2 + origine[0] + deltax, altezza), "red")
    
larghezza = 800
altezza = 600
schermo = pygame.display.set_mode((larghezza, altezza), pygame.HWSURFACE | pygame.DOUBLEBUF)
orologio = pygame.time.Clock()
scala = 40
origine = [0, 0]
deltax, deltay = 0, 0
posiniziale = None
click = False
loop = True
traduttore = {
    "sin" : math.sin,
    "cos" : math.cos,
    "tan" : math.tan,
    "ln" : math.log,
    "log10" : math.log10,
    "arcsin" : math.asin,
    "arccos" : math.acos,
    "arctan" : math.atan,
    "sqrt" : math.sqrt,
    "cbrt" : math.cbrt,
    "e" : math.e,
    "pi" : math.pi,
}
funzione(fx)
while loop:
    eventi = pygame.event.get()
    cliccato = pygame.mouse.get_pressed()
    for evento in eventi:
        if evento.type == pygame.MOUSEWHEEL:
            if(evento.y == 1):
                scala *= 1.05
            else:
                scala /= 1.05
            funzione(espressione = fx)
        if evento.type == pygame.QUIT:
            loop = False
    if cliccato[0] == True and click == False:
        posiniziale = pygame.mouse.get_pos()
        click = True
    elif cliccato[0] == True and click == True:
        funzione(fx, True)
    elif cliccato[0] == False and click == True:
        funzione(fx, False)
        click = False
        posiniziale = None
    orologio.tick(144)
    pygame.display.flip()

pygame.quit()