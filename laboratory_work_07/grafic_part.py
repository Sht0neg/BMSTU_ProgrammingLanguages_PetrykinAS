import turtle as t
from math import sqrt
from random import uniform

def window(xmin, xmax, ymin, ymax):
    sw = t.getcanvas().winfo_screenwidth()
    sh = t.getcanvas().winfo_screenheight()
    k = (xmax - xmin) / (ymax - ymin)
    w = int(sw * 0.8)
    h = int(w / k)
    if h > sh * 0.8:
        h = int(sh * 0.8)
        w = int(h * k)
    t.setup(w, h)
    t.setworldcoordinates(xmin, ymin, xmax, ymax)
    t.hideturtle()
    t.tracer(0)


def axes(xmin, xmax, ymin, ymax):
    h = (xmax - xmin) / 12          
    for s in [0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100]:
        if s >= h:
            h = s
            break
    lx = (xmax - xmin) * 0.008     
    ly = (ymax - ymin) * 0.015      
    t.color("black")
    t.width(1)
    t.up()
    t.goto(xmin, 0)
    t.down()
    t.goto(xmax, 0)
    t.up()
    t.goto(0, ymin)
    t.down()
    t.goto(0, ymax)
    t.up()
    for i in range(int(xmin / h), int(xmax / h) + 1):
        if i == 0:
            continue
        x = i * h
        t.goto(x, 0)
        t.down()
        t.goto(x, ly)
        t.up()
        t.goto(x, -2.5 * ly)
        t.write("{:g}".format(x), align="center", font=("Arial", 8, "normal"))
    for i in range(int(ymin / h), int(ymax / h) + 1):
        if i == 0:
            continue
        y = i * h
        t.goto(0, y)
        t.down()
        t.goto(lx, y)
        t.up()
        t.goto(2 * lx, y)
        t.write("{:g}".format(y), font=("Arial", 8, "normal"))
    t.goto(xmax - 3 * lx, -5 * ly)
    t.write("X", font=("Arial", 12, "bold"))
    t.goto(2 * lx, ymax - 3 * ly)
    t.write("Y", font=("Arial", 12, "bold"))


def graph(xs, ys, name):
    xmin = min(xs)
    xmax = max(xs)
    ymin = min(ys)
    ymax = max(ys)
    if ymin == ymax:
        ymin = ymin - 1
        ymax = ymax + 1
    mx = (xmax - xmin) * 0.1
    my = (ymax - ymin) * 0.15
    xmin = min(xmin, 0) - mx
    xmax = xmax + mx
    ymin = min(ymin, 0) - my
    ymax = ymax + my
    window(xmin, xmax, ymin, ymax)
    t.title(name)
    axes(xmin, xmax, ymin, ymax)
    t.color("blue")
    t.width(2)
    t.up()
    t.goto(xs[0], ys[0])
    t.down()
    for i in range(1, len(xs)):
        if abs(ys[i] - ys[i - 1]) > (ymax - ymin) * 0.3:
            t.up()                  
        t.goto(xs[i], ys[i])
        t.down()
    t.up()
    t.goto(xmin + (xmax - xmin) * 0.03, ymax - (ymax - ymin) * 0.07)
    t.write(name, font=("Arial", 12, "bold"))
    t.update()
    t.done()