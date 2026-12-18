x = float(input('Введите x: '))
y = float(input('Введите y: '))

if x >= 0 and y >= 0 and y <= x and y <= 2 - x * x:
    print(f"Точка ({x:.2f}; {y:.2f}) попадает в область.")
elif x <= 0 and y <= 0 and y >= x and y <= 2 - x * x:
   print(f"Точка ({x:.2f}; {y:.2f}) попадает в область.")
else:
    print(f"Точка ({x:.2f}; {y:.2f}) не попадает в область.")

