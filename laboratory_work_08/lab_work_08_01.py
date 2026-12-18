from tkinter import *

BARS = 6               
FILE = "./laboratory_work_08/data.txt"

COLORS = [("#4a7ebb", "#8ab4e8", "#2c5580"),
          ("#e07b39", "#f2a86b", "#a4531f"),
          ("#5aa469", "#8ccb99", "#357044"),
          ("#c0504d", "#e08c8a", "#8a2f2d"),
          ("#8064a2", "#b09ac9", "#57406f"),
          ("#4bacc6", "#86cfdf", "#2d7d92")]


def read_data():
    names = []
    values = []
    f = open(FILE, encoding="utf-8")
    for line in f:
        name, value = line.split(";")
        names.append(name.strip())
        values.append(float(value))
    f.close()
    return names[:BARS], values[:BARS]


def get_step(ymax):
    step = 1
    while ymax / step > 10:
        step = step * 10
    if ymax / step > 5:
        step = step * 2
    return step


def bar3d(x, y, w, h, d, color):
    front, top, side = color
    cv.create_polygon(x + w, y, x + w + d, y - d,
                      x + w + d, y - h - d, x + w, y - h,
                      fill=side, outline="black")
    cv.create_polygon(x, y - h, x + d, y - h - d,
                      x + w + d, y - h - d, x + w, y - h,
                      fill=top, outline="black")
    cv.create_rectangle(x, y - h, x + w, y, fill=front, outline="black")


def diagram(x0, y0, w, h, names, values):
    step = get_step(max(values))
    top = (int(max(values) / step) + 1) * step
    k = h / top
    n = len(values)
    slot = w / n
    d = slot / 4

    cv.create_line(x0, y0, x0 + w + d + 20, y0, width=2, arrow=LAST)
    cv.create_line(x0, y0, x0, y0 - h - d - 20, width=2, arrow=LAST)

    v = 0
    while v <= top:
        y = y0 - v * k
        cv.create_line(x0, y, x0 + w, y, fill="lightgray", dash=(3, 3))
        cv.create_line(x0 - 6, y, x0, y, width=2)
        cv.create_text(x0 - 10, y, text=str(v), anchor="e", font=("Arial", FS))
        v = v + step

    for i in range(n):
        x = x0 + i * slot + slot / 4
        bh = values[i] * k
        bar3d(x, y0, slot / 2, bh, d, COLORS[i % len(COLORS)])
        cv.create_text(x + slot / 4, y0 + 12, text=names[i],
                       anchor="n", font=("Arial", FS))
        cv.create_text(x + slot / 4 + d, y0 - bh - d - 5, text=str(int(values[i])),
                       anchor="s", font=("Arial", FS, "bold"))

    cv.create_text(x0, y0 - h - d - 25, text="тыс. шт.",
                   anchor="s", font=("Arial", FS))
    cv.create_text(x0 + w, y0 + 45, text="Поставщик",
                   anchor="e", font=("Arial", FS))


names, values = read_data()

root = Tk()
root.title("Лабораторная работа №8, вариант 16")
root.resizable(False, False)

W = root.winfo_screenwidth() * 0.8
H = root.winfo_screenheight() * 0.8
FS = int(H / 60)

cv = Canvas(root, width=W, height=H, bg="white")
cv.pack()

cv.create_text(W / 2, H * 0.06, text="Лидеры мирового рынка ПК, 1996 г.",
               font=("Arial", FS + 6, "bold"))

diagram(W * 0.12, H * 0.82, W * 0.78, H * 0.62, names, values)

root.mainloop()