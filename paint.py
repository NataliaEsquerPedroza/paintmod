# Paint (modified)
# Modificaciones realizadas:
# 1) Nuevo Color Amarillo (Y)
# 2) Circulo implementado
# 3) Rectangulo implementado
# 4) Triangulo implementado

from turtle import *
from math import hypot
from freegames import vector

def line(start, end):
    """Draw line from start to end."""
    up()
    goto(start.x, start.y)
    down()
    goto(end.x, end.y)

def square(start, end):
    """Draw square using horizontal delta as side length."""
    up()
    goto(start.x, start.y)
    down()
    begin_fill()

    side = end.x - start.x
    for _ in range(4):
        forward(side)
        left(90)

    end_fill()

def circle_shape(start, end):
    """Draw a filled circle with center at 'start' and radius to 'end'."""
    r = hypot(end.x - start.x, end.y - start.y)
    if r <= 0:
        return
    up()
    # Move to the bottom point of the circle so turtle.circle draws around the center
    goto(start.x, start.y - r)
    setheading(0)
    down()
    begin_fill()
    circle(r)
    end_fill()

def rectangle(start, end):
    """Draw a filled axis-aligned rectangle from 'start' to 'end'."""
    up()
    goto(start.x, start.y)
    down()
    begin_fill()

    width = end.x - start.x
    height = end.y - start.y

    for _ in range(2):
        forward(width)
        left(90)
        forward(height)
        left(90)

    end_fill()

def triangle(start, end):
    """Draw a filled equilateral triangle with side based on horizontal delta."""
    up()
    goto(start.x, start.y)
    down()
    begin_fill()

    side = end.x - start.x
    for _ in range(3):
        forward(side)
        left(120)

    end_fill()

def tap(x, y):
    """Store starting point or draw the currently selected shape."""
    start = state['start']

    if start is None:
        state['start'] = vector(x, y)
    else:
        shape = state['shape']
        end = vector(x, y)
        shape(start, end)
        state['start'] = None

def store(key, value):
    """Store value in state at key."""
    state[key] = value

# App state and bindings
state = {'start': None, 'shape': line}
setup(420, 420, 370, 0)
onscreenclick(tap)
tracer(0)  # smoother drawing
listen()

# Edit/undo
onkey(undo, 'u')

# Colors
onkey(lambda: color('black'), 'K')
onkey(lambda: color('white'), 'W')
onkey(lambda: color('green'), 'G')
onkey(lambda: color('blue'), 'B')
onkey(lambda: color('red'), 'R')
onkey(lambda: color('yellow'), 'Y')  # New color

# Shape selectors
onkey(lambda: store('shape', line), 'l')
onkey(lambda: store('shape', square), 's')
onkey(lambda: store('shape', circle_shape), 'c')  # Implemented circle
onkey(lambda: store('shape', rectangle), 'r')     # Implemented rectangle
onkey(lambda: store('shape', triangle), 't')      # Implemented triangle

done()