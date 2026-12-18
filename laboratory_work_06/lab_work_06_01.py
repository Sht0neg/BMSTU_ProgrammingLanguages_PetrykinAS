from laboratory_work_01.lab_work_01_02 import fz1, fz2
from laboratory_work_04.lab_work_04_01 import *
from laboratory_work_05.lab_work_05_01 import *

with open("./laboratory_work_06/input1.txt", "r") as ifile:
    head = "       x        y1        y2"
    x = float(ifile.readline())
    output = " {0:7.2f} {1:9.4f} {2:9.4f}".format(x, fz1(x), fz2(x))
    with open("./laboratory_work_06/output1.txt", "w") as ofile:
        ofile.write(head + "\n" + output + "\n")

with open("./laboratory_work_06/input4.txt", "r") as ifile:
    n = int(ifile.readline())
    array = arr(n)
    with open("./laboratory_work_06/output4.txt", "w", encoding="utf-8") as ofile:
        ofile.write("Начальное состояние:\n")
        ofile.write(array_to_string(array) + "\n")
        ofile.write(f"Колличество отрицательных элементов массива: {count_of_negatives(array)}\n")
        ofile.write(
            f"Минимальный по модулю элемент массива: {min_abs(array): 7.3f}, "
            f"сумма элементов после минимального: {sum_after_min_abs(array): 7.3f}\n"
        )
        ofile.write("Отсортированный массив, в котором отрицательные числа возведены в квадрат:\n")
        ofile.write(array_to_string(sorted_arr(array)) + "\n")

with open("./laboratory_work_06/input5.txt", "r", encoding="utf-8") as ifile:
    n, m = map(int, ifile.readline().split("x"))

    matrix = fill_matrix(n, m)
    sorted_matrix = sorted_matrix_by_count_of_reapeted_elements(matrix)

    with open("./laboratory_work_06/output5.txt", "w", encoding="utf-8") as ofile:
        ofile.write(matrix_to_string(matrix) + "\n")
        ofile.write("Матрица отсортированная по строкам с возрастающим кол-вом повторяющихся элементов\n\n")
        ofile.write(matrix_to_string(sorted_matrix) + "\n")
        ofile.write(
            f"Первый столбец со всеми не отрицательными элементами: "
            f"{first_positive_string_of_matrix(matrix, n, m)}\n"
        )