from laboratory_work_04.lab_work_04_01 import *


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
