#. Дан список размера N. Осуществить сдвиг элементов списка вправо на одну
#позицию (при этом A1 перейдет в A2, A2 — в A3, ..., AN-1 — в AN, a исходное значение
#последнего элемента будет потеряно). Первый элемент полученного списка
#положить равным 0.
mylist = []


def shift_right(n):
    print(f"Введите {n} целых чисел (каждое с новой строки):")
    for i in range(n):
        number = int(input())
        mylist.append(number)

    print(f"Исходный список: {mylist}")

    for i in range(n - 1, 0, -1):
        mylist[i] = mylist[i - 1]
    mylist[0] = 0

    print(f"Результат: {mylist}")


try:
    n = int(input("Введите размер списка N: "))
    if n <= 0:
        print("Ошибка: N должно быть больше 0.")
    else:
        shift_right(n)
except ValueError:
    print("Ошибка: вводите только целые числа.")
