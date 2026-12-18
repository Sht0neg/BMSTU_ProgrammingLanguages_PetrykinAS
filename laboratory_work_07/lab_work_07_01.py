from math import sqrt
from grafic_part import graph

def f1(x):
    if x < -3:
        y = 1                       
    elif x < -1:
        y = -x - 2                  
    elif x < 0:
        y = -1 + sqrt(1 - x * x)    
    elif x < 2:
        y = 2 - sqrt(4 - x * x)     
    elif x < 4:
        y = -1
    elif x < 6:
        y = 0.5 * x - 3            
    else:
        y = 0                       
    return y

if __name__ == "__main__":
    xb = float(input("Xнач = "))
    xe = float(input("Xкон = "))
    n = 1000
    h = (xe - xb) / n
    xs = []
    ys = []
    for i in range(n + 1):
        x = xb + i * h
        xs.append(x)
        ys.append(f1(x))
    graph(xs, ys, "Задание 1: график функции")