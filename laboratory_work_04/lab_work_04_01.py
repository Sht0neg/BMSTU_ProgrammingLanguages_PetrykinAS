from random import uniform


def print_array(arr: list):
    for i in arr:
        print(f"{i: 7.3f}", end=" ")

def array_to_string(arr: list):
    return " ".join([f"{i: 7.3f}" for i in arr])



arr = lambda n: [uniform(-5, 5) for i in range(n if n < 30 else 30)]

count_of_negatives = lambda arr: sum(map(lambda x: 1 if x < 0 else 0, arr))

min_abs = lambda arr: min(arr, key=lambda x: abs(x))
sum_after_min_abs = lambda arr: sum(map(abs, arr[arr.index(min_abs(arr) if min_abs(arr) in arr else -min_abs(arr)) + 1:]))

sorted_arr = lambda arr: sorted(map(lambda x: x ** 2 if x < 0 else x, arr))


if __name__ == "__main__":
    n = int(input("Задайте количество элементов в массиве (N<=30) N: "))
    array = arr(n)
    print("Начальное состояние:")
    print_array(array)
    print(f"\nКолличество отрицательных элементов массива: {count_of_negatives(array)}")
    print(f"Минимальный по модулю элемент массива: {min_abs(array): 7.3f}, сумма элементов после минимального: {sum_after_min_abs(array): 7.3f}")
    print("Отсортированный массив, в котором отрицательные числа возведены в квадрат:")
    print_array(sorted_arr(array))
