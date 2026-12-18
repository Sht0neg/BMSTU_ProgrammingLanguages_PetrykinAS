from laboratory_work_05.lab_work_05_01 import *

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