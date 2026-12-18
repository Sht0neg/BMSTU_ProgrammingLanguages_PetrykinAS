from math import sqrt
from random import uniform
from grafic_part import t, window, axes

def in_area(x, y):
    return y <= 2 - x * x and ((y >= 0 and y <= x) or (y <= 0 and y >= x))

if __name__ == "__main__":
    n = 10000
    x1 = -2.1                 
    x2 = sqrt(2)
    y1 = -2.2
    y2 = 1.2
    xmin = x1 - 0.5
    xmax = x2 + 0.6
    ymin = y1 - 0.5
    ymax = y2 + 0.5
    window(xmin, xmax, ymin, ymax)
    t.title("Задание 2: метод Монте-Карло")
    hits = 0
    for i in range(n):
        x = uniform(x1, x2)
        y = uniform(y1, y2)
        t.goto(x, y)
        if in_area(x, y):
            hits = hits + 1
            t.dot(3, "green")
        else:
            t.dot(3, "lightgray")   
    axes(xmin, xmax, ymin, ymax)
    t.color("black")
    t.width(2)
    x = xmin
    t.up()
    while x <= xmax:
        y = 2 - x * x
        if y >= ymin:
            t.goto(x, y)
            t.down()
        else:
            t.up()
        x = x + 0.01
    a = max(xmin, ymin)
    b = min(xmax, ymax)
    t.up()
    t.goto(a, a)
    t.down()
    t.goto(b, b)
    t.up()
    s_rect = (x2 - x1) * (y2 - y1)
    s_mc = s_rect * hits / n        
    s_real = 13 / 6                 
    text = "N = {}\nпопало = {}\nS монте-карло = {:.3f}\nS точная = {:.3f}\nточность = {:.1f}%".format(
        n, hits, s_mc, s_real, 100 * s_mc / s_real)
    print(text)
    t.goto(xmin + 0.05, ymax - 0.5)
    t.write(text, font=("Arial", 11, "normal"))
    t.update()
    t.done()