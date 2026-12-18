from math import *


def fz1(x):
    try:
        tmp11 = x**2 + 2 * x - 3 + (x + 1) * sqrt(x ** 2 - 9)
        tmp12 = x**2 - 2 * x - 3 + (x - 1) * sqrt(x ** 2 - 9)
        z1 = tmp11 / tmp12
    except ValueError:
        print("z1: корень из отрицательного числа (|x| < 3)!")
        z1 = float("nan")
    except ZeroDivisionError:
        print("z1: деление на 0 (x = 3)!")
        z1 = float("nan")
    return z1

def fz2(x):
    try:
        tmp21 = (x + 3) / (x - 3)
        z2 = sqrt(tmp21)
    except ValueError:
        print("z2: корень из отрицательного числа (-3 < x < 3)!")
        z2 = float("nan")
    except ZeroDivisionError:
        print("z2: деление на 0 (x = 3)!")
        z2 = float("nan")
    return z2

if __name__ == "__main__":
    try:
        x = float(input("Введите x: "))
    except ValueError:
        print("Ошибка типа для х!")
        x = 0
    print("x = {:.2f} z1 = {:.4f}".format(x, fz1(x)))
    print("x = {0:.2f} z2 = {1:.4f}".format(x, fz2(x)))
