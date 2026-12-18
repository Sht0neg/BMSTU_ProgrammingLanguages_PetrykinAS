from grafic_part import graph

def f3(x, eps):
    q = (x - 1) / (x + 1)
    a = s = 2 * q
    n = 1
    while abs(a) >= eps:
        a *= q ** 2 * (2 * n - 1) / (2 * n + 1)
        s += a
        n += 1
    return s, n

if __name__ == "__main__":
    xb = float(input("Xнач (x > 0) = "))
    xe = float(input("Xкон = "))
    dx = float(input("шаг dx = "))
    eps = 0.001
    print("+---------+---------+------+")
    print("|    X    |    Y    |  N   |")
    print("+---------+---------+------+")
    x = xb
    while x <= xe:
        y, k = f3(x, eps)
        print("|{:9.3f}|{:9.3f}|{:6d}|".format(x, y, k))
        x = x + dx
    print("+---------+---------+------+")
    n = 1000
    h = (xe - xb) / n
    xs = []
    ys = []
    for i in range(n + 1):
        x = xb + i * h
        y, k = f3(x, eps)
        xs.append(x)
        ys.append(y)
    graph(xs, ys, "Задание 3: ln(x) рядом, eps = 0.001")