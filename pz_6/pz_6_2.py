#Дан целочисленный список A размера N. Переписать в новый целочисленный
#список B того же размера вначале все элементы исходного списка с четными
#номерами, а затем — с нечетными: A2, А4, А6, …, A1, A3, А5, … . Условный
#оператор не использовать.
import random
n = 0
list_b = []
list_a = []

try:
    n = int(input("Введите размер списка: "))
except ValueError:
    print("Вводите только числа.")


def main(n):
    for i in range(n):
        list_a.append(random.randint(-5, 5))

    for i in range(1, n, 2):
        list_b.append(list_a[i])

    for i in range(0, n, 2):
        list_b.append(list_a[i])


main(n)

if not n:
    print()
else:
    print(f"Исходный список A: {list_a}")
    print(f"Результирующий список B: {list_b}")
